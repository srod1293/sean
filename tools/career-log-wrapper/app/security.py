from __future__ import annotations

import base64
import hashlib
import hmac
import json
import re
import time
from pathlib import PurePosixPath
from typing import Any

from fastapi import HTTPException, status

from .models import WritePackage


SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("private_key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{30,255}\b")),
    ("openai_api_key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
)

PLACEHOLDER_MARKERS = ("YOUR_", "REPLACE-", "REPLACE_", "EXAMPLE", "<YOUR", "<TOKEN")


def normalize_and_validate_path(path: str, allowed_prefixes: tuple[str, ...]) -> str:
    normalized = path.strip().replace("\\", "/")
    if not normalized or normalized.startswith("/"):
        raise HTTPException(status_code=400, detail="Path must be repository-relative")

    pure = PurePosixPath(normalized)
    if any(part in {"", ".", ".."} for part in pure.parts):
        raise HTTPException(status_code=400, detail="Path traversal or empty path segments are not allowed")

    normalized = str(pure)
    if not normalized.lower().endswith(".md"):
        raise HTTPException(status_code=400, detail="Only Markdown (.md) files are allowed")

    if not any(normalized.startswith(prefix) for prefix in allowed_prefixes):
        raise HTTPException(status_code=400, detail="Path is outside the allowed career-development prefixes")

    if normalized.startswith(".github/") or "/.github/" in normalized:
        raise HTTPException(status_code=400, detail="GitHub configuration paths are not allowed")

    return normalized


def find_high_confidence_secrets(content: str) -> list[str]:
    upper = content.upper()
    if any(marker in upper for marker in PLACEHOLDER_MARKERS):
        # Still scan other content, but common examples should not trigger merely because of placeholders.
        pass

    findings: list[str] = []
    for label, pattern in SECRET_PATTERNS:
        for match in pattern.finditer(content):
            sample = match.group(0).upper()
            if any(marker in sample for marker in PLACEHOLDER_MARKERS):
                continue
            findings.append(label)
            break
    return findings


def canonical_package_payload(package: WritePackage) -> dict[str, Any]:
    ordered_files = sorted(
        (
            {
                "path": item.path,
                "operation": item.operation,
                "content": item.content,
            }
            for item in package.files
        ),
        key=lambda item: item["path"],
    )
    return {"commit_message": package.commit_message, "files": ordered_files}


def package_hash(package: WritePackage) -> str:
    raw = json.dumps(
        canonical_package_payload(package),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _b64url_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64url_decode(value: str) -> bytes:
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)


def create_approval_token(payload: dict[str, Any], secret: str) -> str:
    body = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    encoded = _b64url_encode(body)
    signature = hmac.new(secret.encode("utf-8"), encoded.encode("ascii"), hashlib.sha256).digest()
    return f"{encoded}.{_b64url_encode(signature)}"


def verify_approval_token(token: str, secret: str) -> dict[str, Any]:
    try:
        encoded, encoded_signature = token.split(".", 1)
        supplied = _b64url_decode(encoded_signature)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Invalid approval token") from exc

    expected = hmac.new(secret.encode("utf-8"), encoded.encode("ascii"), hashlib.sha256).digest()
    if not hmac.compare_digest(supplied, expected):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Approval token signature is invalid")

    try:
        payload = json.loads(_b64url_decode(encoded))
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Approval token payload is invalid") from exc

    if int(payload.get("exp", 0)) < int(time.time()):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Approval token has expired")

    return payload
