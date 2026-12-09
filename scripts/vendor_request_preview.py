#!/usr/bin/env python3
"""
Vendor EDI request preview: read-only Monday queries or local Excel exports.
Produces terminal output and optional --out file; never creates mail drafts,
sends email, or mutates Monday. No real customer, account or deployment data
is embedded. --selftest is offline and uses synthetic fixtures.

    python scripts/vendor_request_preview.py --selftest
    python scripts/vendor_request_preview.py "Example Group" --config /private/config.json
    python scripts/vendor_request_preview.py "Example Group" --config /private/config.json \
        --tracker-xlsx /private/tracker.xlsx --stores-xlsx /private/stores.xlsx

Live API mode requires requests and MONDAY_API_TOKEN. Excel mode requires
openpyxl. Keep configuration, tokens, exports and previews outside Git.
See scripts/README.md for configuration keys and operational limitations.
"""
import argparse
import os
import re
import sys

# --------------------------------------------------------------------------
# Configuration (sanitized defaults; local deployment configuration required)
# --------------------------------------------------------------------------
# Deployment mappings and recipients are supplied locally, never from tracked data.
API_URL = "https://api.monday.com/v2"
API_VERSION = "2024-10"  # inherited source version; live compatibility is unverified
TRACKER_BOARD_ID = 0
TRACKER_COLS = {
    "project": "project", "sites": "sites", "fic": "fic", "phase": "phase",
    "sent": "sent", "emails": "emails", "relation": "relation",
}
STORE_PARENT_PROJECT_COL = "project"
SUBITEM_COLS = {
    "location": "location", "vendor": "vendor", "branch": "branch",
    "account": "account", "confirmed": "confirmed",
}
PFG_TO = ["pfg@example.invalid"]
PANOS_TO = ["panos@example.invalid"]
SYSCO_TO = ["sysco@example.invalid"]
USFOODS_CC = ["implementation@example.invalid"]
EXCLUDED_EMAIL_DOMAIN = "@corporate.example.invalid"
FOOTER = ["Implementation Reviewer", "Implementation team"]

def configure(path):
    """Load explicitly selected local JSON. Never configure an API host or token."""
    import json
    global TRACKER_BOARD_ID, TRACKER_COLS, STORE_PARENT_PROJECT_COL, SUBITEM_COLS
    global PFG_TO, PANOS_TO, SYSCO_TO, USFOODS_CC, EXCLUDED_EMAIL_DOMAIN, FOOTER
    if not path:
        sys.exit("Set MONDAY_PREVIEW_CONFIG or pass --config with an approved local JSON file. "
                 "Use --selftest for offline synthetic checks.")
    try:
        with open(path, encoding="utf-8") as stream:
            cfg = json.load(stream)
        required = {"tracker_board_id", "tracker_cols", "store_parent_project_col",
                    "subitem_cols", "pfg_to", "panos_to", "sysco_to", "usfoods_cc",
                    "excluded_email_domain", "footer"}
        if not isinstance(cfg, dict) or set(cfg) != required:
            raise ValueError("Configuration keys must match the documented schema")
        board_id = cfg["tracker_board_id"]
        if isinstance(board_id, bool) or not isinstance(board_id, int) or board_id <= 0:
            raise ValueError("tracker_board_id must be a positive integer")
        for field, expected in (("tracker_cols", TRACKER_COLS), ("subitem_cols", SUBITEM_COLS)):
            values = cfg[field]
            if not isinstance(values, dict) or set(values) != set(expected):
                raise ValueError(field + " has missing or unexpected column keys")
            if any(not isinstance(v, str) or not v.strip() for v in values.values()):
                raise ValueError(field + " must contain nonempty column IDs")
        for field in ("store_parent_project_col", "excluded_email_domain"):
            if not isinstance(cfg[field], str) or not cfg[field].strip():
                raise ValueError(field + " must be nonempty text")
        if not cfg["excluded_email_domain"].startswith("@"):
            raise ValueError("excluded_email_domain must start with @")
        for field in ("pfg_to", "panos_to", "sysco_to", "usfoods_cc", "footer"):
            values = cfg[field]
            if not isinstance(values, list) or not values or any(
                    not isinstance(v, str) or not v.strip() for v in values):
                raise ValueError(field + " must be a nonempty list of text")
            if field != "footer" and any("@" not in v or "\n" in v or "\r" in v for v in values):
                raise ValueError(field + " contains an invalid recipient")
    except (OSError, ValueError, TypeError) as exc:
        sys.exit("Invalid preview configuration: " + str(exc))
    TRACKER_BOARD_ID = board_id
    TRACKER_COLS = dict(cfg["tracker_cols"])
    STORE_PARENT_PROJECT_COL = cfg["store_parent_project_col"]
    SUBITEM_COLS = dict(cfg["subitem_cols"])
    PFG_TO, PANOS_TO = list(cfg["pfg_to"]), list(cfg["panos_to"])
    SYSCO_TO, USFOODS_CC = list(cfg["sysco_to"]), list(cfg["usfoods_cc"])
    EXCLUDED_EMAIL_DOMAIN = cfg["excluded_email_domain"].lower()
    FOOTER = list(cfg["footer"])


# Vendor routing by Mainline Vendor label prefix (case-insensitive)
VENDOR_PREFIXES = [("PFG", "PFG"), ("US Foods", "US Foods"),
                   ("Panos", "Panos"), ("Sysco", "Sysco")]

# Email text shared by the vendor-facing requests
TABLE_HEADER_4 = ["Store Number", "Account #", "Opco", "Vendor Branch ID"]
CLOSING = [
    "Once the integration is established, please provide the last two "
    "weeks of invoices, if possible.",
    "Please reach out with any questions or let me know if there is "
    "anything I can do to help.",
]


# --------------------------------------------------------------------------
# Pure logic (no network) - this is what --selftest exercises
# --------------------------------------------------------------------------
def classify_vendor(label):
    """Return 'PFG', 'US Foods', 'Panos', 'Sysco', or None (not built yet)."""
    low = (label or "").strip().lower()
    for prefix, entity in VENDOR_PREFIXES:
        if low.startswith(prefix.lower()):
            return entity
    return None


def clean_location(location, number):
    """'North Popeyes' -> 'North'; '90003 East' -> 'East';
    empty, just 'Popeyes', or same as number -> ''."""
    loc = re.sub(r"\s+Popeyes\s*$", "", (location or "").strip(), flags=re.I)
    loc = re.sub(r"^\d+\s+", "", loc)          # drop a leading store number
    return "" if loc == number or loc.lower() == "popeyes" else loc


def location_number_mismatch(location, number):
    """Leading number in Location Name that differs from the store number."""
    m = re.match(r"^(\d+)\s+\S", (location or "").strip())
    return m.group(1) if m and m.group(1) != number else None


def store_label(store):
    loc = clean_location(store["location"], store["number"])
    return f"{store['number']} - {loc}" if loc else store["number"]


def store_sort_key(store):
    n = store["number"]
    return (0, int(n)) if n.isdigit() else (1, n)


def parse_emails(raw):
    parts = re.split(r"[;\n,]+", raw or "")
    return [p.strip() for p in parts if "@" in p]


def client_emails(raw):
    """All addresses except Popeyes corporate."""
    return [e for e in parse_emails(raw)
            if not e.lower().endswith(EXCLUDED_EMAIL_DOMAIN)]


def first_name(item_name):
    """'Example, Alex / Example Group' -> 'Alex'.
    Returns None when it cannot be read reliably (entities, several people)."""
    seg = (item_name or "").split(" / ")[0].strip()
    if seg.count(",") != 1 or "&" in seg or re.search(r"\band\b", seg, re.I):
        return None
    after = seg.split(",", 1)[1].strip()
    token = after.split()[0] if after.split() else ""
    return token if re.fullmatch(r"[A-Za-z'\-\.]+", token) else None


def account_signature(account):
    a = (account or "").strip()
    if not a:
        return "EMPTY"
    if a.isdigit():
        return "digits"
    if a.isalpha():
        return "letters"
    return "mixed"


def build_pfg_email(project, stores):
    rows = sorted(stores, key=store_sort_key)
    return {
        "to": list(PFG_TO),
        "cc": [],
        "subject": f"New EDI for Popeyes {project} - Par OPs",
        "greeting": "Hello PFG/Reinhart Team,",
        "paragraphs": [
            f"Popeyes franchisee {project} needs to establish the Popeyes EDI "
            "integration. This includes:",
        ],
        "bullets": ["Purchase orders", "Invoices", "Credit memos", "Order guides"],
        "after_bullets": [
            "Could you please provide the warehouse location for the stores "
            "below and get the integration started?",
        ],
        "table_header": ["Store Number", "Account #", "Opco", "Vendor Branch ID"],
        "table_rows": [[store_label(s), s["account"], s["vendor"], s["branch"]]
                       for s in rows],
        "closing": [
            "Once the integration is established, please provide the last two "
            "weeks of invoices, if possible.",
            "Please reach out with any questions or let me know if there is "
            "anything I can do to help.",
        ],
        "footer": FOOTER,
    }


def _store_rows(stores):
    return [[store_label(s), s["account"], s["vendor"], s["branch"]]
            for s in sorted(stores, key=store_sort_key)]


def build_panos_email(project, stores):
    """Panos Foods (we contact them on the franchisee's behalf). Invoices only:
    Panos PO integration is not built yet."""
    return {
        "to": list(PANOS_TO),
        "cc": [],
        "subject": f"New EDI for Popeyes {project} - Panos Foods - Par OPs",
        "greeting": "Hello Panos/NEC Team,",
        "paragraphs": [
            f"Popeyes franchisee {project} needs to establish the Popeyes EDI "
            "integration with Panos Foods. This includes:",
        ],
        "bullets": ["Invoices"],
        "after_bullets": [
            "Could you please get the integration started for the stores below?",
        ],
        "table_header": list(TABLE_HEADER_4),
        "table_rows": _store_rows(stores),
        "closing": list(CLOSING),
        "footer": FOOTER,
    }


def build_sysco_email(project, stores):
    """Sysco (we contact them on the franchisee's behalf; 3-way NDA required)."""
    return {
        "to": list(SYSCO_TO),
        "cc": [],
        "subject": f"New EDI for Popeyes {project} - Sysco - Par OPs",
        "greeting": "Hello Sysco Team,",
        "paragraphs": [
            f"Popeyes franchisee {project} needs to establish the Popeyes EDI "
            "integration with Sysco. This includes:",
        ],
        "bullets": ["Purchase orders", "Invoices", "Credit memos", "Order guides"],
        "after_bullets": [
            "Could you please get the integration started for the stores below?",
        ],
        "table_header": list(TABLE_HEADER_4),
        "table_rows": _store_rows(stores),
        # NDA line sits between the table and the closing lines
        "closing": [
            "Please note that a 3-way NDA is required. Please send the NDA to "
            "me, or let me know the process for completing it.",
        ] + list(CLOSING),
        "footer": FOOTER,
    }


def build_usfoods_email(project, item_name, to_list):
    name = first_name(item_name)
    return {
        "to": to_list,
        "cc": list(USFOODS_CC),
        "subject": f"US Foods Integration to PAR OPS - {project}",
        "greeting": f"Hi {name}," if name else "Hello,",
        "paragraphs": [
            "US Foods protocol is for the Franchisee to make the initial contact "
            "to request an EDI integration with PAR OPS. Please reach out to your "
            "US Foods Rep to request that they set up an EDI integration with us "
            "for your stores. Please copy all of our PAR OPS team cc'd in this "
            "email when you send the request so that we can all stay informed and "
            "answer any questions that may arise.",
            "Confirm the current NDA requirements and approved signing contact "
            "through your organization before requesting an integration.",
            "Once US Foods has set up the EDI integration, they will share the "
            "configuration details with you. Transfer credentials only through an "
            "approved secure channel, never by ordinary email.",
            "Thanks,",
        ],
        "bullets": [],
        "after_bullets": [],
        "table_header": [],
        "table_rows": [],
        "closing": [],
        "footer": FOOTER,
    }


def analyze(tracker, store_parent_project, stores, person=None):
    """Build the emails and the checks for one group. Pure function."""
    project = (tracker["project"] or tracker["name"]).strip()
    emails, checks = [], []

    confirmed = [s for s in stores if s["confirmed"]]
    excluded = [s for s in stores if not s["confirmed"]]
    if excluded:
        checks.append("Excluded (Confirm Address not checked): "
                      + ", ".join(sorted((s["number"] for s in excluded), key=lambda n: (len(n), n))))

    # Site-count check
    try:
        sites = int(float(tracker["sites"]))
        if sites != len(confirmed):
            checks.append(f"Number of Sites = {sites} but {len(confirmed)} confirmed "
                          f"store(s) found ({len(stores)} total).")
    except (TypeError, ValueError):
        checks.append("Number of Sites is blank or not a number on the tracker.")

    # Group confirmed stores by vendor entity
    groups, unsupported = {}, {}
    for s in confirmed:
        entity = classify_vendor(s["vendor"])
        if entity:
            groups.setdefault(entity, []).append(s)
        else:
            unsupported.setdefault(s["vendor"] or "(blank)", []).append(s["number"])

    if "PFG" in groups:
        emails.append(("PFG", build_pfg_email(project, groups["PFG"])))
    if "Panos" in groups:
        emails.append(("Panos", build_panos_email(project, groups["Panos"])))
        checks.append("Panos: PO integration is not built yet; this request "
                      "covers invoices only.")
    if "Sysco" in groups:
        emails.append(("Sysco", build_sysco_email(project, groups["Sysco"])))
        checks.append("Sysco: a 3-way NDA is required; the email asks the Sysco "
                      "contacts to send it or explain their process. Confirm the "
                      "wording before sending.")
    if "US Foods" in groups:
        to_list = client_emails(tracker["emails"])
        if to_list:
            emails.append(("US Foods", build_usfoods_email(project, tracker["name"], to_list)))
        else:
            checks.append("US Foods stores found but no non-Popeyes client email "
                          "on the tracker - no draft preview built.")
        if first_name(tracker["name"]) is None:
            checks.append("US Foods greeting: could not read a single first name "
                          f"from '{tracker['name']}' - preview uses 'Hello,'.")

    for vendor, nums in unsupported.items():
        checks.append(f"Not yet built, skipped: {vendor} (stores {', '.join(nums)}).")

    # Guards and mismatches
    if (tracker["sent"] or "").strip().lower() == "yes":
        checks.append("Vendor Request Sent is already 'Yes' - confirm before re-sending.")
    if person and person.lower() not in (tracker["fic"] or "").lower():
        checks.append(f"{person} is not listed in FIC Assigned ({tracker['fic'] or 'empty'}).")
    if (store_parent_project and store_parent_project.strip().lower()
            != project.lower()):
        checks.append(f"Name differs between boards: tracker '{project}' "
                      f"(used) vs store board '{store_parent_project.strip()}'.")

    # Account # pattern check within each opco
    by_opco = {}
    for s in confirmed:
        by_opco.setdefault(s["vendor"], set()).add(account_signature(s["account"]))
    for opco, sigs in by_opco.items():
        if "EMPTY" in sigs:
            checks.append(f"Missing account # for one or more stores on {opco}.")
        if len(sigs - {"EMPTY"}) > 1:
            checks.append(f"Account # formats are mixed within {opco} "
                          f"({', '.join(sorted(sigs - {'EMPTY'}))}) - worth a glance.")

    # Location Name starts with a different store number than the subitem name
    for s in confirmed:
        other = location_number_mismatch(s["location"], s["number"])
        if other:
            checks.append(f"Store {s['number']}: Location Name '{s['location']}' "
                          f"starts with a different number ({other}) - confirm which is right.")

    # Blank branch ID
    for s in confirmed:
        if not (s["branch"] or "").strip():
            checks.append(f"Store {s['number']} has no Vendor Branch ID.")

    return emails, checks


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------
def render_email(kind, e):
    out = [f"===== {kind} EMAIL PREVIEW =====",
           "To:      " + "; ".join(e["to"]),
           "CC:      " + ("; ".join(e["cc"]) if e["cc"] else "(none)"),
           "Subject: " + e["subject"], "", e["greeting"], ""]
    for p in e["paragraphs"]:
        out += [p, ""]
    for b in e["bullets"]:
        out.append(f"  - {b}")
    if e["bullets"]:
        out.append("")
    for p in e["after_bullets"]:
        out += [p, ""]
    if e["table_rows"]:
        grid = [e["table_header"]] + e["table_rows"]
        widths = [max(len(str(r[i])) for r in grid) for i in range(len(grid[0]))]
        line = lambda r: " | ".join(str(c).ljust(w) for c, w in zip(r, widths))
        out.append(line(grid[0]))
        out.append("-+-".join("-" * w for w in widths))
        out += [line(r) for r in grid[1:]]
        out.append("")
    for p in e["closing"]:
        out += [p, ""]
    out += e["footer"]
    return "\n".join(out)


def render_report(header, emails, checks):
    parts = [header, ""]
    parts += [render_email(k, e) + "\n" for k, e in emails] or ["(No supported-vendor email preview was built.)\n"]
    parts.append("===== CHECKS =====")
    parts += [f"- {c}" for c in checks] or ["- None. Everything looked consistent."]
    parts.append("")
    parts.append("Reminder: preview only. Nothing was created, sent, or changed in Monday.")
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Monday API (read-only queries)
# --------------------------------------------------------------------------
def load_token():
    token = os.environ.get("MONDAY_API_TOKEN")
    if not token:
        envfile = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
        if os.path.exists(envfile):
            for line in open(envfile, encoding="utf-8"):
                if line.strip().startswith("MONDAY_API_TOKEN="):
                    token = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not token:
        sys.exit("MONDAY_API_TOKEN is not set. See the setup notes at the top of this file.")
    return token


def gql(query, variables=None):
    import requests  # imported here so --selftest works without the package
    r = requests.post(
        API_URL,
        json={"query": query, "variables": variables or {}},
        headers={"Authorization": load_token(), "API-Version": API_VERSION,
                 "Content-Type": "application/json"},
        timeout=60,
    )
    if r.status_code == 401:
        sys.exit("Monday rejected the token (401). Check MONDAY_API_TOKEN.")
    r.raise_for_status()
    data = r.json()
    if data.get("errors"):
        sys.exit(f"Monday API error: {data['errors']}")
    return data["data"]


def fetch_tracker_items():
    ids = list(TRACKER_COLS.values())
    frag = ("items{id name column_values(ids:%s){id text "
            "... on BoardRelationValue{linked_item_ids}}}" % str(ids).replace("'", '"'))
    d = gql("query{boards(ids:[%d]){items_page(limit:100){cursor %s}}}" % (TRACKER_BOARD_ID, frag))
    page = d["boards"][0]["items_page"]
    items, cursor = list(page["items"]), page["cursor"]
    while cursor:
        d = gql('query($c:String!){next_items_page(limit:100,cursor:$c){cursor %s}}' % frag, {"c": cursor})
        page = d["next_items_page"]
        items += page["items"]
        cursor = page["cursor"]
    return items


def tracker_record(item):
    cv = {c["id"]: c for c in item["column_values"]}
    text = lambda k: (cv.get(TRACKER_COLS[k], {}).get("text") or "").strip()
    rel = cv.get(TRACKER_COLS["relation"], {}).get("linked_item_ids") or []
    return {"id": item["id"], "name": item["name"], "project": text("project"),
            "sites": text("sites"), "fic": text("fic"), "phase": text("phase"),
            "sent": text("sent"), "emails": cv.get(TRACKER_COLS["emails"], {}).get("text") or "",
            "relation_id": rel[0] if rel else None}


def fetch_store_data(parent_id):
    d = gql('query($i:[ID!]){items(ids:$i){id name column_values(ids:["%s"]){text} subitems{id name}}}'
            % STORE_PARENT_PROJECT_COL, {"i": [parent_id]})
    parent = d["items"][0]
    parent_project = (parent["column_values"][0]["text"] or "") if parent["column_values"] else ""
    sub_ids = [s["id"] for s in parent["subitems"] or []]
    stores = []
    if sub_ids:
        cols = str(list(SUBITEM_COLS.values())).replace("'", '"')
        d = gql("query($i:[ID!]){items(ids:$i){id name column_values(ids:%s){id text "
                "... on CheckboxValue{checked}}}}" % cols, {"i": sub_ids})
        for it in d["items"]:
            cv = {c["id"]: c for c in it["column_values"]}
            g = lambda k: (cv.get(SUBITEM_COLS[k], {}).get("text") or "").strip()
            stores.append({
                "number": it["name"].strip(), "location": g("location"),
                "vendor": g("vendor"), "branch": g("branch"), "account": g("account"),
                "confirmed": bool(cv.get(SUBITEM_COLS["confirmed"], {}).get("checked")),
            })
    return parent_project, stores


def match_records(records, query):
    """Match tracker records by item name or PAR Project Name (case-insensitive, partial)."""
    q = query.strip().lower()
    return [r for r in records if q in r["name"].lower() or q in (r["project"] or "").lower()]


# --------------------------------------------------------------------------
# Excel export readers (alternative to the API; read-only)
# --------------------------------------------------------------------------
def _rows(path):
    try:
        import openpyxl
    except ImportError:
        sys.exit("Reading Excel exports needs openpyxl: pip install openpyxl")
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    rows = [list(r) for r in wb.worksheets[0].iter_rows(values_only=True)]
    wb.close()
    return rows


def _cell(row, idx):
    if idx is None or idx >= len(row) or row[idx] is None:
        return ""
    return str(row[idx]).strip()


def _col(header, name=None, contains=None):
    """Index of the first header cell equal to `name` or containing `contains`."""
    for i, h in enumerate(header):
        hs = str(h or "").strip().lower()
        if name and hs == name.lower():
            return i
        if contains and contains.lower() in hs:
            return i
    return None


def _checked(value):
    return str(value or "").strip().lower() not in ("", "false", "no", "0", "none")


def _nonempty(row):
    return sum(1 for c in row if c is not None and str(c).strip() != "")


def load_tracker_xlsx(path):
    """Parse a Monday board export of the tracker into tracker records."""
    records, header, ix = [], None, {}
    for r in _rows(path):
        first = _cell(r, 0)
        if first == "Name":
            header = r
            ix = {"project": _col(header, "PAR Project Name"),
                  "sites": _col(header, "Number of Sites"),
                  "fic": _col(header, "FIC Assigned"),
                  "phase": _col(header, "Implementation Phase"),
                  "sent": _col(header, "Vendor Request Sent"),
                  "emails": _col(header, "Email Addresses"),
                  "relation": _col(header, contains="duplicate of guest")}
            continue
        if header is None or not first or _nonempty(r) <= 1:
            continue  # title rows, group labels, blank/summary rows
        records.append({
            "id": None, "name": first,
            "project": _cell(r, ix["project"]), "sites": _cell(r, ix["sites"]),
            "fic": _cell(r, ix["fic"]), "phase": _cell(r, ix["phase"]),
            "sent": _cell(r, ix["sent"]), "emails": _cell(r, ix["emails"]),
            "relation_id": None, "relation_name": _cell(r, ix["relation"]),
        })
    if not records:
        sys.exit(f"No tracker rows found in {path}. Is this the tracker export?")
    return records


def load_stores_xlsx(path):
    """Parse the store-board export: parent rows, each followed by its own
    subitem header row and subitem (store) rows."""
    groups, parent_hdr, sub_hdr, cur, pix, six = [], None, None, None, {}, {}
    for r in _rows(path):
        c0, c1 = _cell(r, 0), _cell(r, 1)
        if c0 == "Name":
            parent_hdr, sub_hdr, cur = r, None, None
            pix = {"project": _col(parent_hdr, "PAR Project Name")}
            continue
        if c0 == "Subitems" and c1 == "Name":
            sub_hdr = r
            six = {"location": _col(sub_hdr, "Location Name"),
                   "vendor": _col(sub_hdr, "Mainline Vendor"),
                   "branch": _col(sub_hdr, "Mainline Vendor Branch ID"),
                   "account": _col(sub_hdr, "Mainline Vendor Unit ID"),
                   "confirmed": _col(sub_hdr, "Confirm Address")}
            continue
        if parent_hdr is None:
            continue
        if c0 and _nonempty(r) > 1:                       # a franchise-group row
            cur = {"name": c0, "project": _cell(r, pix["project"]), "stores": []}
            groups.append(cur)
            sub_hdr = None
        elif not c0 and c1 and sub_hdr is not None and cur is not None:   # a store row
            cur["stores"].append({
                "number": c1, "location": _cell(r, six["location"]),
                "vendor": _cell(r, six["vendor"]), "branch": _cell(r, six["branch"]),
                "account": _cell(r, six["account"]),
                "confirmed": _checked(r[six["confirmed"]] if six["confirmed"] is not None
                                      and six["confirmed"] < len(r) else None),
            })
    if not groups:
        sys.exit(f"No franchise groups found in {path}. Is this the store-board export?")
    return groups


# --------------------------------------------------------------------------
# Self-test (offline). Synthetic fixtures only; no live customer data.
# --------------------------------------------------------------------------
def _store(n, loc, vendor, branch, acct, ok=True):
    return {"number": n, "location": loc, "vendor": vendor, "branch": branch,
            "account": acct, "confirmed": ok}


def selftest():
    """Synthetic offline regression checks; no credentials or network."""
    import json
    import tempfile
    from contextlib import redirect_stdout
    from io import StringIO
    from unittest.mock import patch
    failures = []
    def check(label, cond):
        print(("PASS  " if cond else "FAIL  ") + label)
        if not cond:
            failures.append(label)
    tracker = {"name": "Example, Alex / Example Group", "project": "Example Group",
               "sites": "4", "fic": "Reviewer", "sent": "Not Yet",
               "emails": "internal@corporate.example.invalid; client@example.invalid"}
    stores = [
        _store("90001", "90001 North", "Panos - Example", "BR-A", "A-001"),
        _store("90002", "99902 South", "PFG - Example", "BR-B", "2002"),
        _store("90003", "90003 East", "Sysco - Example", "BR-C", "3003"),
        _store("90004", "90004 West", "US Foods - Example", "BR-D", "4004"),
    ]
    # All calls in this test, including main(), must remain offline.
    with patch("socket.socket", side_effect=AssertionError("Network forbidden in selftest")):
        emails, checks = analyze(tracker, "Example Group", stores, person="Reviewer")
        result = dict(emails)
        check("all four vendors routed", sorted(result) == ["PFG", "Panos", "Sysco", "US Foods"])
        check("Panos invoice-only template", result["Panos"]["bullets"] == ["Invoices"])
        check("Sysco NDA advisory", "NDA" in result["Sysco"]["closing"][0])
        check("number mismatch detected", any("90002" in c and "99902" in c for c in checks))
        check("client recipients filtered", result["US Foods"]["to"] == ["client@example.invalid"])
        check("first name used", result["US Foods"]["greeting"] == "Hi Alex,")
        check("no client table", not result["US Foods"]["table_rows"])
        check("leading store number removed", store_label(stores[2]) == "90003 - East")
        check("numeric sorting", sorted([stores[2], stores[0]], key=store_sort_key)[0] == stores[0])
        check("ambiguous first name rejected", first_name("Example, Alex & Jamie") is None)
        check("entity first name rejected", first_name("Example Group") is None)
        changed = dict(tracker, sites="5", sent="Yes", fic="Other")
        _, warns = analyze(changed, "Different Group", stores, person="Reviewer")
        check("site mismatch detected", any("Number of Sites" in c for c in warns))
        check("sent warning", any("already 'Yes'" in c for c in warns))
        check("assignee warning", any("not listed" in c for c in warns))
        check("project mismatch warning", any("Name differs" in c for c in warns))
        omitted = [dict(stores[0], confirmed=False)]
        out, warns = analyze(dict(tracker, sites="1"), "Example Group", omitted)
        check("unconfirmed excluded", not out and any("Excluded" in c for c in warns))
        out, warns = analyze(dict(tracker, sites="1"), "Example Group",
                             [_store("90005", "Center", "Unknown", "", "")])
        check("unknown vendor skipped", not out and any("Not yet built" in c for c in warns))
        _, warns = analyze(dict(tracker, sites="2"), "Example Group",
                          [_store("90006", "One", "PFG - Example", "", ""),
                           _store("90007", "Two", "PFG - Example", "BR", "ABC")])
        check("missing branch detected", any("no Vendor Branch ID" in c for c in warns))
        check("missing account detected", any("Missing account" in c for c in warns))
        check("preview rendered", "EMAIL PREVIEW" in render_report("Synthetic", emails, checks))
        with tempfile.TemporaryDirectory() as directory:
            config = {
                "tracker_board_id": 1, "tracker_cols": dict(TRACKER_COLS),
                "store_parent_project_col": "project", "subitem_cols": dict(SUBITEM_COLS),
                "pfg_to": ["pfg@example.invalid"], "panos_to": ["panos@example.invalid"],
                "sysco_to": ["sysco@example.invalid"],
                "usfoods_cc": ["implementation@example.invalid"],
                "excluded_email_domain": "@corporate.example.invalid",
                "footer": ["Reviewer", "Example team"],
            }
            cfgpath = os.path.join(directory, "config.json")
            with open(cfgpath, "w", encoding="utf-8") as stream:
                json.dump(config, stream)
            configure(cfgpath)
            check("local configuration loaded", TRACKER_BOARD_ID == 1)
            try:
                configure(None)
                check("missing configuration rejected", False)
            except SystemExit:
                check("missing configuration rejected", True)
            try:
                with open(cfgpath, "w", encoding="utf-8") as stream:
                    json.dump(dict(config, tracker_board_id=0), stream)
                configure(cfgpath)
                check("invalid configuration rejected", False)
            except SystemExit:
                check("invalid configuration rejected", True)
            try:
                import openpyxl
            except ImportError:
                print("SKIP  Excel regression checks: openpyxl unavailable")
            else:
                wb = openpyxl.Workbook()
                ws = wb.active
                ws.append(["Name", "PAR Project Name", "Number of Sites", "FIC Assigned",
                           "Implementation Phase", "Email Addresses", "Duplicate of Guest",
                           "Vendor Request Sent"])
                ws.append(["Example, Alex", "Example Group", "1", "Reviewer", "Review",
                           "client@example.invalid", "Example, Alex", "Not Yet"])
                tp = os.path.join(directory, "tracker.xlsx")
                wb.save(tp)
                wb.close()
                wb = openpyxl.Workbook()
                ws = wb.active
                ws.append(["Name", "PAR Project Name"])
                ws.append(["Example, Alex", "Example Group"])
                ws.append(["Subitems", "Name", "Location Name", "Confirm Address",
                           "Mainline Vendor", "Mainline Vendor Branch ID", "Mainline Vendor Unit ID"])
                ws.append([None, "90002", "99902 South", "v", "PFG - Example", "BR", "A-002"])
                ws.append([None, "90003", "East", None, "Sysco - Example", "BR", "A-003"])
                sp = os.path.join(directory, "stores.xlsx")
                wb.save(sp)
                wb.close()
                records, groups = load_tracker_xlsx(tp), load_stores_xlsx(sp)
                check("Excel tracker parsed", len(records) == 1 and records[0]["project"] == "Example Group")
                check("Excel store group parsed", len(groups) == 1 and len(groups[0]["stores"]) == 2)
                check("Excel checkbox parsed", [s["confirmed"] for s in groups[0]["stores"]] == [True, False])
                check("Excel account parsed", groups[0]["stores"][0]["account"] == "A-002")
                with open(cfgpath, "w", encoding="utf-8") as stream:
                    json.dump(config, stream)
                preview = os.path.join(directory, "preview.txt")
                with patch.object(sys, "argv", ["preview", "Example Group", "--config", cfgpath,
                                              "--tracker-xlsx", tp, "--stores-xlsx", sp, "--out", preview]):
                    captured = StringIO()
                    with redirect_stdout(captured):
                        main()
                with open(preview, encoding="utf-8") as stream:
                    report = stream.read()
                check("Excel CLI output saved", "PFG EMAIL PREVIEW" in report and "90002" in report)
                check("Excel CLI mismatch shown", "99902" in report and "different number" in report)
    if failures:
        sys.exit(str(len(failures)) + " self-test(s) failed")
    print("All self-tests passed.")


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="Preview Popeyes vendor EDI request emails (read-only).")
    ap.add_argument("group", nargs="?", help="tracker item name or PAR Project Name (partial ok)")
    ap.add_argument("--person", help="your name; adds a warning if you are not in FIC Assigned")
    ap.add_argument("--out", help="also save the preview to this text file")
    ap.add_argument("--tracker-xlsx", help="tracker board Excel export (use instead of the API)")
    ap.add_argument("--stores-xlsx", help="store board Excel export (use instead of the API)")
    ap.add_argument("--config", default=os.environ.get("MONDAY_PREVIEW_CONFIG"),
                    help="approved local JSON configuration; keep outside Git")
    ap.add_argument("--selftest", action="store_true", help="run offline logic tests and exit")
    a = ap.parse_args()

    if a.selftest:
        return selftest()
    configure(a.config)
    if not a.group:
        ap.error("provide a group name, or use --selftest")
    if bool(a.tracker_xlsx) != bool(a.stores_xlsx):
        ap.error("--tracker-xlsx and --stores-xlsx must be used together")

    extra_checks = []
    if a.tracker_xlsx:
        # ---- Excel export mode (snapshot data) ----
        import time
        records = load_tracker_xlsx(a.tracker_xlsx)
        hits = match_records(records, a.group)
        store_groups = load_stores_xlsx(a.stores_xlsx)
        for label, path in (("tracker", a.tracker_xlsx), ("store board", a.stores_xlsx)):
            age_h = (time.time() - os.path.getmtime(path)) / 3600
            stamp = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(path)))
            extra_checks.append(f"Data source is an Excel export of the {label} saved {stamp}"
                                + (" - more than a day old; re-export for current data." if age_h > 24 else "."))
    else:
        # ---- Live API mode ----
        records = [tracker_record(i) for i in fetch_tracker_items()]
        hits = match_records(records, a.group)
        store_groups = None

    if not hits:
        sys.exit(f"No tracker item matched '{a.group}'.")
    if len(hits) > 1:
        print(f"'{a.group}' matched {len(hits)} items; be more specific:")
        for h in hits:
            print(f"  - {h['name']}  (PAR Project Name: {h['project']})")
        sys.exit(1)
    t = hits[0]

    if store_groups is not None:
        key = (t.get("relation_name") or t["name"]).strip().lower()
        matches = [g for g in store_groups if g["name"].strip().lower() == key]
        if not matches:
            sys.exit(f"The store-board export has no group named '{t.get('relation_name') or t['name']}'.")
        if len(matches) > 1:
            sys.exit(f"The store-board export has {len(matches)} groups named "
                     f"'{matches[0]['name']}'; cannot tell which one to use.")
        parent_project, stores = matches[0]["project"], matches[0]["stores"]
    else:
        if not t["relation_id"]:
            sys.exit(f"'{t['name']}' has no linked store-board item (relation column is empty).")
        parent_project, stores = fetch_store_data(t["relation_id"])

    emails, checks = analyze(t, parent_project, stores, person=a.person)
    checks += extra_checks
    header = (f"Group: {t['name']}   |   PAR Project Name: {t['project'] or '(blank)'}   |   "
              f"Phase: {t['phase'] or '-'}   |   Vendor Request Sent: {t['sent'] or '-'}   |   "
              f"FIC: {t['fic'] or '-'}")
    report = render_report(header, emails, checks)
    print(report)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"\nSaved to {a.out}")


if __name__ == "__main__":
    main()
