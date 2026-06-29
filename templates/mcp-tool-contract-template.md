# MCP Tool Contract Template

## Purpose

This template defines the business and technical contract for an AI-accessible tool.

Use this when designing MCP-style tools, API-backed AI actions, agent tools, internal workflow tools, or structured AI capabilities that connect to files, systems, APIs, databases, or business workflows.

The goal is to make each tool clear, governed, reusable, testable, and understandable by both business and technical stakeholders.

---

## 1. Tool Summary

| Field | Details |
| --- | --- |
| Tool Name |  |
| Tool Namespace |  |
| Business Domain |  |
| Tool Owner |  |
| Technical Owner |  |
| Version |  |
| Status | Proposed / Discovery / Prototype / Pilot / Production / Deprecated |
| Last Updated |  |

### Example Tool Names

- `restaurant.analyze_menu_risk`
- `market.compare_trade_area`
- `finance.summarize_public_company`
- `regulatory.monitor_rule_changes`
- `security.check_vendor_vulnerabilities`
- `housing.evaluate_site_market`
- `supply_chain.assess_commodity_pressure`

---

## 2. Business Purpose

### What business problem does this tool solve?

Describe the business problem, workflow gap, risk, or opportunity this tool addresses.

### Why should this be exposed as an AI-accessible tool?

Explain why an AI assistant, agent, or workflow needs access to this capability.

### Business value

Select all that apply:

- Time savings
- Error reduction
- Risk detection
- Decision support
- Research acceleration
- Workflow automation
- Compliance support
- Operational visibility
- Customer experience improvement
- Cost avoidance
- Revenue support
- Quality assurance

### Example value statement

> This tool allows an AI assistant to analyze menu and pricing data before deployment, identify potential risk, and produce a structured review summary for human validation.

---

## 3. Intended Users

### Primary User

Who is the main user of the AI workflow that calls this tool?

### Secondary Users

Who benefits from the output?

### Stakeholders

Examples:

- Product
- Engineering
- Operations
- Professional Services
- Support
- Security
- Compliance
- Finance
- Customer Success
- Leadership

---

## 4. Tool Trigger

### When should the AI call this tool?

Describe the conditions where this tool should be used.

Examples:

- When a user asks to analyze menu deployment risk
- When a user uploads pricing files for review
- When a user asks for a public company summary
- When a user asks to compare trade-area demographics
- When a user asks whether a vendor has known vulnerabilities
- When a user asks for regulatory changes affecting a market

### When should the AI not call this tool?

Describe conditions where the tool should not be used.

Examples:

- Required inputs are missing
- User does not have permission
- The request is outside the tool’s business purpose
- The data source is unavailable
- Human approval is required first
- The task should be handled manually

---

## 5. Inputs

### Required inputs

| Input Name | Type | Required? | Description | Example |
| --- | --- | --- | --- | --- |
|  |  | Yes / No |  |  |

### Optional inputs

| Input Name | Type | Required? | Description | Example |
| --- | --- | --- | --- | --- |
|  |  | Yes / No |  |  |

### Input validation rules

Document rules for acceptable input.

Examples:

- File must be CSV or XLSX
- Date must use `YYYY-MM-DD`
- Company ticker must be valid
- Location must include city and state
- PLU must be numeric
- User must provide at least one source file
- Public API query must include a valid parameter

---

## 6. Outputs

### Expected output format

Select one or more:

- Markdown summary
- Structured table
- JSON
- CSV
- Report
- Risk score
- Recommendation memo
- Checklist
- Dashboard-ready data
- Ticket-ready summary
- Executive briefing

### Output fields

| Output Field | Type | Description | Example |
| --- | --- | --- | --- |
|  |  |  |  |

### Example output summary

```text
Summary:
Key Findings:
Risks:
Recommended Actions:
Confidence Notes:
Sources Used:
Human Review Required: