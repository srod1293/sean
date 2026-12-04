# AI Platforms Documentation

This folder contains reference material for comparing AI platforms, selecting the right tool for specific workflows, and maintaining AI platform decision guidance over time.

## Purpose

Use this section as the repositoryâ€™s source of truth for understanding how different AI platforms, agents, coding tools, workflow tools, and enterprise assistants compare.

The goal is to help answer questions such as:

* Which AI platform should be used for a specific type of work?
* When should Claude, ChatGPT, Codex, Microsoft Copilot, Copilot Studio, or GitHub Copilot be used?
* How do similar features map across platforms?
* What are the strengths, limitations, and best-fit use cases for each system?
* How should AI workflow decisions be documented and updated over time?

## Documents

| Document | Description |
| --- | --- |
| [AI Platform Feature Comparison & Usage Guide](ai-platform-feature-comparison-and-usage-guide.md) | Compares AI platforms, coding tools, workflow assistants, and best-fit use cases. |
| [Enterprise AI Product Solution Architecture Capability Model](enterprise-ai-product-solution-architecture-capability-model.md) | Defines the end-to-end enterprise AI architecture model from business strategy through measurement and scaling. |
| [MCP Integration and Public API Context Strategy](mcp/README.md) | Index for MCP tool design, public API context strategy, and AI-accessible business capabilities. |
| [Public API Catalog for MCP Context Strategy](mcp/public-api-catalog.md) | Catalog of public APIs and open data sources for AI MCP workflows, monitoring, analysis, and decision support. |
| [UI Tools for AI Tool Product Development](ui-tools-for-ai-tool-product-development.md) | Explains UI, product design, diagramming, and prototyping tools for AI-enabled workflows. |
| [Weekly Intelligence and Evidence-Based Product Opportunity Discovery](weekly-intelligence-workflow.md) | Proposed workflow for evidence-based summaries, product discovery and human-reviewed validation. |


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

* [`../../README.md`](../../README.md) â€” repository-level overview
* [`../../templates/`](../../templates/) â€” reusable checklists, prompts, and workflow templates
* [`../../assets/`](../../assets/) â€” supporting visuals and screenshots
* [`../../.github/`](../../.github/) â€” GitHub-specific repository configuration

