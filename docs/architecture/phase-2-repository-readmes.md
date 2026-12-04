# Phase 2 Repository README Package

---

# Source File: docs/README.md

# Documentation

This folder contains supporting documentation for the Enterprise AI Product Solution Architecture Framework.

Use this section for long-form guides, setup notes, architecture references, process documentation, decision records, troubleshooting notes, and reusable AI solution design guidance.

---

## Purpose

The `docs/` folder is the long-term documentation home for the repository.

It explains:

* How the repository is organized
* How AI platforms are compared
* How enterprise AI solution architecture decisions are documented
* How MCP, public APIs, UI design, and governance patterns are evaluated
* How reusable AI workflows and case studies are developed over time

---

## Documentation Sections

| Section                                                                       | Purpose                                                                                                                                  |
| ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| [AI Platforms](docs/ai-platforms/README.md)                                        | Reference material for comparing AI platforms, agents, coding tools, workflow tools, MCP patterns, and enterprise AI platform decisions. |
| [MCP Integration and Public API Context Strategy](docs/ai-platforms/mcp/README.md) | Documentation for designing AI-accessible tools, API integrations, public data context, and MCP-style business capabilities.             |
| UI Product Design                                                             | Guidance for designing user-facing AI workflows, interfaces, prototypes, review queues, and approval experiences.                        |
| Governance                                                                    | AI risk, readiness, human review, source quality, auditability, and enterprise control patterns.                                         |
| Portfolio Positioning                                                         | Documentation explaining how the repository demonstrates marketable AI product and solution architecture skills.                         |

---

## Key Documents

| Document                                                                                                                                     | Description                                                                                                                 |
| -------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| [AI Platforms Documentation](docs/ai-platforms/README.md)                                                                                         | Index for AI platform comparison and architecture documentation.                                                            |
| [Enterprise AI Product Solution Architecture Capability Model](docs/ai-platforms/enterprise-ai-product-solution-architecture-capability-model.md) | Defines the end-to-end enterprise AI architecture model from business strategy through measurement and scaling.             |
| [AI Platform Feature Comparison & Usage Guide](docs/ai-platforms/ai-platform-feature-comparison-and-usage-guide.md)                               | Compares AI platforms, coding tools, workflow assistants, and best-fit use cases.                                           |
| [MCP Integration and Public API Context Strategy](docs/ai-platforms/mcp/README.md)                                                                | Index for MCP tool design, public API context strategy, and AI-accessible business capabilities.                            |
| [Public API Catalog for MCP Context Strategy](docs/ai-platforms/mcp/public-api-catalog.md)                                                        | Catalog of public APIs and open data sources that can support AI MCP workflows, monitoring, analysis, and decision support. |
| [UI Tools for AI Tool Product Development](docs/ai-platforms/ui-tools-for-ai-tool-product-development.md)                                         | Explains UI, design, diagramming, and prototyping tools for AI product workflow development.                                |

---

## Related Template Library

Reusable templates are stored in the root-level [`templates/`](templates/README.md) folder.

Key templates include:

| Template                                                                     | Purpose                                                                                                      |
| ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| [AI Use Case Intake Template](templates/ai-use-case-intake-template.md)   | Captures business need, workflow, value, data needs, platform fit, governance concerns, and success metrics. |
| [MCP Tool Contract Template](templates/mcp-tool-contract-template.md)     | Defines the business and technical contract for an AI-accessible tool.                                       |
| [UI Tool Evaluation Checklist](templates/ui-tool-evaluation-checklist.md) | Helps select the right UI, design, diagramming, or prototyping tool for AI product development.              |

---

## Recommended Future Contents

As the repository grows, this folder may include:

* `overview.md` — high-level explanation of the project
* `setup.md` — setup and configuration instructions
* `decisions/` — important decisions and reasoning
* `troubleshooting.md` — common issues and resolutions
* `references.md` — useful links, tools, or supporting material
* `governance/` — AI risk, readiness, and review documentation
* `portfolio/` — career positioning and interview explanation material

---

## Maintenance Guidelines

* Keep documentation clear and current.
* Link new documents from the most relevant index page.
* Use plain language so future users can understand the material quickly.
* Document why important decisions were made.
* Avoid storing passwords, API keys, credentials, or sensitive information.
* Prefer reusable templates and repeatable patterns over one-time notes.


---

# Source File: templates/README.md

# Templates

This folder contains reusable templates, checklists, prompts, and workflow artifacts for the Enterprise AI Product Solution Architecture Framework.

Templates should be used to make AI solution design repeatable, reviewable, and easier to apply across different business use cases.

---

## Purpose

The `templates/` folder supports repeatable AI workflow development.

Use these templates to:

- Capture AI use case requests
- Evaluate AI platform fit
- Define MCP/tool contracts
- Select UI and product design tools
- Assess governance and readiness
- Document success metrics
- Support pilot and MVP planning

---

## Templates

| Template | Purpose |
| --- | --- |
| [AI Use Case Intake Template](templates/ai-use-case-intake-template.md) | Captures business need, workflow, value, data needs, platform fit, governance concerns, and success metrics. |
| [MCP Tool Contract Template](templates/mcp-tool-contract-template.md) | Defines the business and technical contract for an AI-accessible tool. |
| [UI Tool Evaluation Checklist](templates/ui-tool-evaluation-checklist.md) | Helps select the right UI, design, diagramming, or prototyping tool for AI product development. |

---

## How to Use These Templates

1. Start with the AI Use Case Intake Template to define the business problem and expected value.
2. Use the MCP Tool Contract Template when the AI workflow needs access to files, APIs, systems, or business actions.
3. Use the UI Tool Evaluation Checklist when the workflow needs a user-facing interface, prototype, dashboard, review queue, or approval experience.

---

## Maintenance Guidelines

- Keep templates generic enough to reuse across business domains.
- Add examples only when they clarify the intended use.
- Avoid storing confidential, customer-specific, or credential-related information.
- Link new templates from this README.
- Prefer clear business language over overly technical wording.

---

# Source File: tools/career-log-wrapper/README.md

# Career Log Wrapper API

A narrow FastAPI service that connects the Career Development Log Custom GPT to `seanrpar/sean/main`.

## Security model

The service:

- authenticates the GPT with a separate wrapper API bearer key;
- keeps the GitHub token server-side;
- hard-codes owner, repository, and branch through environment variables;
- permits Markdown writes only under approved prefixes;
- rejects deletes, path traversal, and force pushes;
- blocks common high-confidence credential patterns;
- prepares an HMAC-signed exact-package approval token;
- rejects any package changed after preparation;
- rejects publishing when `main` changed after preparation;
- creates one Git commit containing all approved file changes.

## Environment variables

Copy `.env.example` to `.env` for local use. Do not commit `.env`.

Required:

- `GITHUB_TOKEN`
- `WRAPPER_API_KEY`
- `APPROVAL_SIGNING_SECRET`

Configured defaults:

- `GITHUB_OWNER=seanrpar`
- `GITHUB_REPO=sean`
- `GITHUB_BRANCH=main`
- `ALLOWED_PREFIXES=docs/career-development/,templates/career-development/`

## GitHub token permissions

Use a fine-grained personal access token restricted to `sean` with repository **Contents: Read and write**. Do not grant Workflows permission because this wrapper rejects `.github/` paths.

## Run locally on Windows PowerShell

```powershell
cd wrapper-api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Fill in the three required secrets in .env
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Local API documentation:

```text
http://127.0.0.1:8000/docs
```

## Run tests

```powershell
pytest
```

## Docker

```powershell
docker build -t career-log-wrapper .
docker run --rm -p 8000:8000 --env-file .env career-log-wrapper
```

## Deploy

Deploy the Docker image or Python service to an HTTPS host that supports:

- TLS 1.2 or later on port 443;
- environment-variable secrets;
- request/response payloads below 100,000 characters;
- responses within 45 seconds;
- outbound HTTPS access to `api.github.com`.

Once deployed:

1. replace `https://YOUR-WRAPPER-DOMAIN.example.com` in `../openapi/action-schema.yaml`;
2. configure GPT Action authentication as **API Key** with **Bearer** auth;
3. enter the value of `WRAPPER_API_KEY` in the GPT editor;
4. paste the schema into the GPT Action editor;
5. test every operation before enabling live writes.

## Production notes

- Keep the GPT private during initial testing.
- Add host-level rate limiting.
- Rotate the wrapper key and GitHub token periodically.
- Do not log request bodies in production because they may contain career records.
- Restrict application logs to paths, hashes, result codes, and commit SHAs.
- Use one application instance or an external lock if concurrent publishing becomes possible.

---

# Source File: docs/career-development/README.md

# Career Development

This directory contains Sean Rogers's structured career-development records.

## Indexes

- [Career Development Log](docs/career-development/career-development-log.md)
- [Skills Index](docs/career-development/skills-index.md)
- [Goals and Development Plan](docs/career-development/goals-and-development-plan.md)
- [Restaurant Technology Framework](docs/career-development/restaurant-technology-framework/README.md)
- [The Off-Prem Customer Journey](docs/career-development/off-prem-customer-journey/README.md)
- [Open API Framework](docs/career-development/open-api-framework/README.md)
- [Restaurant Technology KPIs](docs/career-development/restaurant-technology-kpis/README.md)

## Records

- `training/` — processed training lessons
- `certifications/` — confirmed certification records
- `applied-learning/` — examples of learning used in real projects
- `source-notes/` — original transcripts or source notes only when explicitly requested

## Record standards

- Training records use YAML front matter and Markdown.
- Missing metadata remains blank or is marked `unknown`.
- Source-supported content is separated from interpretation and suggested application.
- Sensitive or confidential information must be sanitized before repository storage.
- The original transcript is not stored unless explicitly requested.

---

# Source File: docs/ai-platforms/README.md

# AI Platforms Documentation

This folder contains reference material for comparing AI platforms, selecting the right tool for specific workflows, and maintaining AI platform decision guidance over time.

## Purpose

Use this section as the repository’s source of truth for understanding how different AI platforms, agents, coding tools, workflow tools, and enterprise assistants compare.

The goal is to help answer questions such as:

* Which AI platform should be used for a specific type of work?
* When should Claude, ChatGPT, Codex, Microsoft Copilot, Copilot Studio, or GitHub Copilot be used?
* How do similar features map across platforms?
* What are the strengths, limitations, and best-fit use cases for each system?
* How should AI workflow decisions be documented and updated over time?

## Documents

| Document | Description |
| --- | --- |
| [AI Platform Feature Comparison & Usage Guide](docs/ai-platforms/ai-platform-feature-comparison-and-usage-guide.md) | Compares AI platforms, coding tools, workflow assistants, and best-fit use cases. |
| [Enterprise AI Product Solution Architecture Capability Model](docs/ai-platforms/enterprise-ai-product-solution-architecture-capability-model.md) | Defines the end-to-end enterprise AI architecture model from business strategy through measurement and scaling. |
| [MCP Integration and Public API Context Strategy](docs/ai-platforms/mcp/README.md) | Index for MCP tool design, public API context strategy, and AI-accessible business capabilities. |
| [Public API Catalog for MCP Context Strategy](docs/ai-platforms/mcp/public-api-catalog.md) | Catalog of public APIs and open data sources for AI MCP workflows, monitoring, analysis, and decision support. |
| [UI Tools for AI Tool Product Development](docs/ai-platforms/ui-tools-for-ai-tool-product-development.md) | Explains UI, product design, diagramming, and prototyping tools for AI-enabled workflows. |
```


## Recommended Future Additions

As this documentation grows, consider adding:

| Future Document          | Purpose                                                                                                                                   |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `decision-framework.md`  | A shorter decision guide for choosing the right AI platform before starting a task.                                                       |
| `platform-update-log.md` | A running log of major AI platform feature updates, naming changes, and guidance changes.                                                 |
| `workflow-examples.md`   | Practical examples showing which tool to use for common business, productivity, coding, and documentation workflows.                      |
| `feature-crosswalk.md`   | A dedicated feature-mapping table comparing terms like Skills, Projects, Agents, Subagents, Artifacts, Connectors, Memory, and Knowledge. |

## How to Use This Folder

Use the documents in this folder when:

* Evaluating which AI platform to use for a specific task
* Creating or updating AI workflow documentation
* Comparing platform features and terminology
* Designing repeatable AI-assisted business processes
* Building internal guidance for AI tool usage
* Deciding whether a task belongs in ChatGPT, Claude, Codex, Microsoft Copilot, Copilot Studio, or GitHub Copilot

## Maintenance Guidelines

When updating this folder:

1. Keep the main comparison guide current as platform features change.
2. Add source notes or links when documenting platform-specific capabilities.
3. Use clear commit messages when adding or updating guidance.
4. Update this README whenever a new document is added to the folder.
5. Keep long-form documentation in `docs/`.
6. Keep reusable checklists and templates in `templates/`.
7. Keep GitHub-specific workflow configuration in `.github/`.

## Related Repository Areas

* [`../../README.md`](../../README.md) — repository-level overview
* [`../../templates/`](../../templates/) — reusable checklists, prompts, and workflow templates
* [`../../assets/`](../../assets/) — supporting visuals and screenshots
* [`../../.github/`](../../.github/) — GitHub-specific repository configuration
