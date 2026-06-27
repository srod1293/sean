# MCP Integration Patterns

This document explains how Model Context Protocol, or MCP, should be considered when designing AI agent workflows, platform integrations, and future repository guidance.

MCP should be treated as an external tool and data integration layer for AI agents. It becomes relevant when an AI assistant needs to interact with systems beyond the immediate chat context, such as repositories, databases, APIs, documentation servers, files, Slack, GitHub, or other business systems.

## Purpose

Use this document to decide:

* When MCP is needed
* What type of MCP server pattern is appropriate
* How MCP compares to connectors, apps, and Copilot Studio actions
* What safety, permission, and authentication considerations are required
* Whether an MCP workflow should be documented, templated, or implemented

## Core Concept

MCP is most useful when an AI agent needs controlled access to external systems.

Examples include:

* Reading GitHub issues or pull requests
* Searching documentation
* Querying a database
* Looking up information in an internal system
* Connecting to a remote API
* Accessing local files through an approved server
* Giving an agent a repeatable toolset for a workflow

MCP should not be the default choice for every AI task. Many tasks can be handled with normal chat context, uploaded files, project files, or simple prompts.

## When MCP Is Useful

| Situation                                                                 |  MCP Relevance | Reason                                                                            |
| ------------------------------------------------------------------------- | -------------: | --------------------------------------------------------------------------------- |
| The agent needs live access to GitHub issues, PRs, or repository metadata |           High | MCP can expose GitHub tools to the agent.                                         |
| The agent needs to query a database                                       |           High | MCP can expose controlled query tools.                                            |
| The agent needs to connect to an API                                      |           High | MCP can expose API-backed tools.                                                  |
| The agent needs to search external documentation                          |           High | MCP can expose documentation search tools.                                        |
| The agent only needs to summarize pasted text                             |            Low | MCP is unnecessary.                                                               |
| The agent only needs to compare uploaded files once                       |            Low | File upload or data analysis is usually simpler.                                  |
| The task is a repeatable business workflow with external systems          | Medium to High | MCP may be useful if connectors or native platform integrations are insufficient. |
| The workflow is Microsoft 365-specific                                    |         Medium | Copilot Studio or Microsoft Graph connectors may be a better first choice.        |

## How MCP Fits Into the Platform Comparison

| Capability Area             | Claude / Claude Code                        | ChatGPT / Codex                                       | Microsoft Copilot                                                      |
| --------------------------- | ------------------------------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- |
| External tool access        | MCP servers, connectors, Claude Code tools  | Apps, connectors, custom actions, MCP where supported | Copilot Studio actions, Power Platform connectors, Graph connectors    |
| Repository workflows        | Claude Code with MCP or built-in repo tools | Codex or ChatGPT with GitHub/repo access              | GitHub Copilot                                                         |
| Business process automation | Claude agents with MCP tools                | ChatGPT agent or custom apps/actions                  | Copilot Studio agents and Power Automate                               |
| Enterprise data grounding   | Connectors or MCP                           | Apps/connectors/project knowledge                     | Microsoft Graph, SharePoint, OneDrive, Teams, Copilot Studio knowledge |
| Custom tool creation        | MCP servers or SDK tools                    | Custom actions/apps/tools                             | Copilot Studio actions/connectors                                      |

## Decision Rule

Use this decision rule before adding MCP to a workflow:

```text
If the AI can complete the task from pasted context, uploaded files, or project documents, MCP is probably not needed.

If the AI must retrieve live data, call an external service, inspect a repository, query a database, or act through an approved tool, MCP may be appropriate.

If the work is inside Microsoft 365 and needs enterprise governance, evaluate Microsoft Copilot Studio or Microsoft Graph connectors before building an MCP workflow.

If the work is software/repository-centric, evaluate Claude Code, Codex, or GitHub Copilot before adding MCP.
```

## Common MCP Server Patterns

### 1. Local stdio MCP Server

Use this pattern when the MCP server runs as a local process on the same machine as the agent.

Best for:

* Local development
* Filesystem access
* Local repository tools
* CLI-backed integrations
* Developer experimentation

Example use cases:

* Allowing an agent to inspect local project files
* Connecting to a local development tool
* Running a server through `npx`
* Testing an MCP server before remote deployment

Important considerations:

* Local servers may have file or system access.
* Credentials should come from environment variables.
* The tool scope should be limited to only what the workflow requires.

### 2. HTTP or SSE MCP Server

Use this pattern when the MCP server is hosted remotely or exposes tools over a network endpoint.

Best for:

* Cloud-hosted APIs
* Shared team tools
* Documentation servers
* Internal services
* Hosted business integrations

Example use cases:

* Connecting to a documentation search service
* Calling a remote company API
* Connecting to a hosted MCP server for GitHub, Slack, or internal systems

Important considerations:

* Network access and firewall rules may affect reliability.
* Authentication headers or tokens may be required.
* Remote tools should be reviewed for security and permission boundaries.

### 3. SDK-Based MCP Server

Use this pattern when custom tools are defined directly inside an SDK application.

Best for:

* Custom internal applications
* Controlled tool definitions
* Specialized workflows
* Agent applications that need embedded tools

Example use cases:

* Creating a custom workflow agent
* Exposing only a small set of approved internal actions
* Building a dedicated agent application with tightly controlled tool access

Important considerations:

* This pattern requires more engineering effort.
* Tool behavior should be tested and logged.
* Permissions should be explicit.

## Tool Naming Pattern

MCP tools commonly follow this pattern:

```text
mcp__<server-name>__<tool-name>
```

Example:

```text
mcp__github__list_issues
```

This naming pattern is important because permission rules often reference MCP tools by name.

## Permission Guidance

MCP tools should require explicit approval before use.

Use a narrow permission model whenever possible.

Preferred pattern:

```text
Allow only the specific MCP tools required for the workflow.
```

Examples:

```text
mcp__github__list_issues
mcp__github__search_issues
mcp__postgres__query
```

Use wildcard access only when the entire server is trusted and all tools are needed:

```text
mcp__github__*
```

Avoid broad permission bypasses unless there is a strong reason and appropriate review. A workflow should not grant more tool access than the task requires.

## Authentication Guidance

Most useful MCP servers require credentials.

Common credential patterns include:

* Environment variables
* HTTP headers
* OAuth access tokens
* Local configuration values
* Secret management through the hosting environment

Do not commit real credentials to GitHub.

Recommended repository safety pattern:

```text
.env
.env.*
!.env.example
```

Recommended example file:

```text
.env.example
```

Example placeholder values:

```text
GITHUB_TOKEN=
API_TOKEN=
DATABASE_URL=
```

## Recommended Repository Approach

For this repository, MCP should be documented before it is configured.

Recommended order:

```text
1. Document MCP concepts and integration patterns.
2. Add an MCP evaluation checklist.
3. Add example configuration files only.
4. Add real MCP configuration only when there is a specific workflow to support.
5. Avoid committing secrets or production credentials.
```

Do not add a real `.mcp.json` file until there is an active Claude Code or Agent SDK workflow that requires it.

A safer first step is an example file:

```text
.mcp.example.json
```

## Example MCP Configuration Pattern

Use example configuration files for documentation and onboarding only.

Example:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

This example shows the pattern without storing an actual token.

## Risk Review Before Using MCP

Before enabling an MCP server, answer these questions:

* What external system will the agent access?
* What tools does the MCP server expose?
* Can tool access be limited to only the required tools?
* Does the server read data, write data, or trigger actions?
* Does the server require credentials?
* Are credentials stored safely outside the repository?
* Could the agent access sensitive, customer, financial, or production data?
* Is human approval required before the agent takes action?
* Is this better handled by an existing connector, app, or Copilot Studio action?
* Should the workflow be documented as a repeatable process?

## MCP vs. Other Integration Options

| Integration Option          | Best Used When                                                                  |
| --------------------------- | ------------------------------------------------------------------------------- |
| Pasted context              | The task is simple and the needed information is already available.             |
| Uploaded files              | The task involves one-time file review or comparison.                           |
| ChatGPT Project files       | The task needs reusable project context.                                        |
| Custom GPT or ChatGPT Skill | The workflow should be reusable inside ChatGPT.                                 |
| Claude Skill                | The workflow should be reusable inside Claude.                                  |
| MCP server                  | The agent needs external tools, APIs, databases, repositories, or live systems. |
| Copilot Studio action       | The workflow is enterprise-governed and Microsoft 365 or Power Platform based.  |
| GitHub Copilot              | The work is primarily IDE, repository, or code implementation focused.          |
| Codex                       | The deliverable is working code, a script, a repo change, or a pull request.    |

## Recommended Use Cases for This Repository

MCP may become useful for this repository if future workflows include:

* Reading GitHub issues to summarize open documentation tasks
* Searching repository files for outdated AI platform guidance
* Checking whether documentation links are stale
* Querying a structured knowledge source
* Connecting to an internal documentation system
* Creating a governed agent that can inspect but not modify repository content
* Building an AI workflow that uses approved tools instead of manual copy/paste

## What Not to Do Yet

Avoid these steps until there is a clear implementation need:

* Do not add real credentials.
* Do not commit a real production `.mcp.json`.
* Do not grant wildcard access to unknown MCP servers.
* Do not connect to production systems without a review process.
* Do not use MCP when simple uploaded-file analysis is enough.
* Do not treat MCP as a replacement for good documentation, templates, and source control.

## Maintenance Guidelines

When this document is updated:

1. Confirm whether the MCP guidance still reflects current platform behavior.
2. Update examples if MCP configuration patterns change.
3. Add links or source notes when documenting platform-specific behavior.
4. Update `docs/ai-platforms/README.md` if new MCP-related documents are added.
5. Add or update templates when MCP guidance becomes repeatable.
6. Review `.gitignore` before adding any files related to credentials or environment configuration.

## Related Documents

* [AI Platform Feature Comparison & Usage Guide](ai-platform-feature-comparison-and-usage-guide.md)
* [AI Platforms Documentation Index](README.md)
* [AI Platform Decision Checklist](../../templates/ai-platform-decision-checklist.md)
