# MCP Server Evaluation Checklist

Use this checklist before enabling, testing, or documenting an MCP server for an AI agent workflow.

The goal is to confirm that the MCP server is useful, safe, appropriately scoped, and aligned to the task before it is connected to Claude, Claude Code, ChatGPT, Codex, or another agent environment.

## 1. Use Case Summary

**MCP server name:**

**Date reviewed:**

**Reviewer / owner:**

**Primary workflow or task:**

```text
Describe what this MCP server will help the agent do.
```

## 2. Why MCP Is Needed

Check all that apply.

* [ ] The agent needs live access to an external system.
* [ ] The agent needs to query an API.
* [ ] The agent needs to search documentation.
* [ ] The agent needs to inspect GitHub issues, pull requests, or repository data.
* [ ] The agent needs database access.
* [ ] The agent needs controlled local file access.
* [ ] The agent needs to trigger an approved external action.
* [ ] The task cannot be completed with pasted context, uploaded files, or project documents alone.

**Reason MCP is appropriate:**

```text
Explain why MCP is the right integration pattern for this workflow.
```

## 3. Server Type

Select the server pattern.

* [ ] Local stdio server
* [ ] HTTP server
* [ ] SSE server
* [ ] SDK-based server
* [ ] Hosted third-party MCP server
* [ ] Custom internal MCP server
* [ ] Unknown / needs review

**Server source or documentation link:**

```text
Add package name, repository, documentation link, or internal reference.
```

## 4. Systems the Server Can Access

Check all that apply.

* [ ] Local filesystem
* [ ] GitHub
* [ ] Slack or messaging platform
* [ ] Documentation system
* [ ] Database
* [ ] Internal API
* [ ] External API
* [ ] Cloud storage
* [ ] Microsoft 365
* [ ] Customer data system
* [ ] Production system
* [ ] Other:

**Access notes:**

```text
Describe what systems the server can read from or write to.
```

## 5. Tool Inventory

List the tools exposed by the MCP server.

| Tool Name | Purpose | Read / Write / Action | Required? |
| --------- | ------- | --------------------- | --------- |
|           |         |                       |           |
|           |         |                       |           |
|           |         |                       |           |

## 6. Permission Scope

Use the narrowest possible permission model.

* [ ] Only specific required tools will be allowed.
* [ ] Wildcard access is required.
* [ ] Wildcard access is not required.
* [ ] Human approval is required before tool use.
* [ ] Human approval is required before write/action tools.
* [ ] Tool permissions need further review.

**Allowed tools:**

```text
Example:
mcp__github__list_issues
mcp__github__search_issues
mcp__postgres__query
```

**Permission concerns:**

```text
Document any permission risks or open questions.
```

## 7. Authentication and Secrets

Check all that apply.

* [ ] Server requires no credentials.
* [ ] Server uses environment variables.
* [ ] Server uses an API token.
* [ ] Server uses OAuth.
* [ ] Server uses headers.
* [ ] Server uses local config.
* [ ] Server uses cloud or hosted secrets.
* [ ] Secret handling needs review.

**Credential names required:**

```text
Example:
GITHUB_TOKEN
API_TOKEN
DATABASE_URL
```

**Secret safety review:**

* [ ] No real credentials will be committed to GitHub.
* [ ] `.env` files are ignored.
* [ ] `.env.example` uses placeholders only.
* [ ] Tokens are limited in scope.
* [ ] Tokens can be rotated if exposed.
* [ ] Production credentials are not used for testing.

## 8. Data Sensitivity

Check any data the MCP server may access.

* [ ] Public data only
* [ ] Internal documentation
* [ ] Repository data
* [ ] Customer data
* [ ] Pricing or financial data
* [ ] Employee or HR data
* [ ] Production system data
* [ ] Credentials or secrets
* [ ] Sensitive business data
* [ ] Unknown / needs review

**Data sensitivity notes:**

```text
Document what data may be exposed to the agent through this MCP server.
```

## 9. Read / Write / Action Risk

Classify the server behavior.

* [ ] Read-only
* [ ] Read and write
* [ ] Can trigger external actions
* [ ] Can modify files
* [ ] Can modify GitHub issues or pull requests
* [ ] Can send messages
* [ ] Can query production data
* [ ] Can update production data
* [ ] Risk level unknown

**Risk rating:**

* [ ] Low
* [ ] Medium
* [ ] High
* [ ] Needs review

**Risk notes:**

```text
Explain the main risk and how it will be controlled.
```

## 10. Safer Alternatives

Before approving MCP, consider whether a simpler option is enough.

| Alternative                        | Could This Work? | Notes |
| ---------------------------------- | ---------------- | ----- |
| Pasted context                     |                  |       |
| Uploaded files                     |                  |       |
| Project files                      |                  |       |
| ChatGPT Skill or Custom GPT        |                  |       |
| Claude Skill                       |                  |       |
| Codex or Claude Code without MCP   |                  |       |
| GitHub Copilot                     |                  |       |
| Microsoft Copilot Studio connector |                  |       |

## 11. Approval Decision

Select one.

* [ ] Approved for experimentation
* [ ] Approved for regular use
* [ ] Approved for read-only use only
* [ ] Approved with restricted tools only
* [ ] Needs additional review
* [ ] Not approved

**Decision rationale:**

```text
Explain why this MCP server is approved, restricted, or rejected.
```

**Required follow-up actions:**

```text
List any setup, documentation, testing, or security steps needed before use.
```

## 12. Implementation Notes

**Configuration file needed?**

* [ ] No configuration file needed
* [ ] `.mcp.example.json` only
* [ ] Real `.mcp.json` needed
* [ ] Environment file needed
* [ ] `.env.example` needed
* [ ] Additional setup documentation needed

**Implementation notes:**

```text
Document setup steps, command examples, environment variables, or workflow notes.
```

## 13. Post-Test Review

Complete this section after testing.

**What worked well?**

```text
Capture successful behavior.
```

**What failed or needs improvement?**

```text
Capture errors, limitations, or missing tools.
```

**Should this MCP server be added to a reusable workflow?**

* [ ] Yes
* [ ] No
* [ ] Not yet

**Recommended next step:**

```text
Document the next action.
```
