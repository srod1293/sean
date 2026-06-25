# AI Platform Feature Comparison & Usage Guide

**Platforms covered:** Claude, ChatGPT, Codex, Microsoft Copilot, GitHub Copilot, and Microsoft Copilot Studio  
**Prepared for:** Sean Rogers  
**Last updated:** June 25, 2026  
**Purpose:** Provide a practical reference for deciding which AI platform, feature set, or workflow pattern to use depending on the task, context, governance needs, and desired output.

---

## 1. Executive Summary

The key takeaway from this comparison is that the platforms should not be evaluated only as competing chatbots. They are better understood as different types of AI work environments:

| Platform / Tool | Best Simple Description | Best Used For |
|---|---|---|
| **Claude** | Reasoning and writing partner with strong long-form synthesis and agentic extensions | Deep analysis, writing, documentation, strategy, transcript synthesis, Claude Code, Claude Cowork |
| **ChatGPT** | General-purpose AI workspace | Files, spreadsheets, research, repeatable workflows, Projects, Custom GPTs, Skills, apps/connectors, agentic work |
| **Codex** | OpenAI’s software engineering agent | Repositories, code changes, scripts, debugging, tests, pull-request-style implementation |
| **Microsoft 365 Copilot** | Enterprise productivity AI inside Microsoft 365 | Outlook, Teams, Word, Excel, PowerPoint, SharePoint, OneDrive, permissioned work data |
| **Microsoft Copilot Studio** | Low-code/no-code agent builder for enterprise workflows | Governed agents, business process automation, enterprise data grounding, Power Platform connectors |
| **GitHub Copilot** | Microsoft/GitHub coding assistant and coding agent ecosystem | IDE assistance, repository-level coding, developer productivity |

The highest-value operating model is to choose the platform based on the **type of work**:

- **Use Claude** when the primary need is reasoning, synthesis, writing quality, or polished documentation.
- **Use ChatGPT** when the primary need is a flexible AI workspace for files, analysis, repeatable prompts, Projects, Custom GPTs, Skills, research, and business workflows.
- **Use Codex** when the output should become working code, a script, a repository change, a validation utility, or an automation tool.
- **Use Microsoft Copilot** when the needed context already lives in Microsoft 365 and permission-aware enterprise grounding matters.
- **Use Copilot Studio** when the goal is a governed business agent connected to Microsoft or enterprise systems.
- **Use GitHub Copilot** when the work is developer-centric and lives in GitHub, an IDE, or a code repository.

---

## 2. Core Mental Model

The simplest way to remember the differences:

```text
Claude = best thinking and writing partner
ChatGPT = best all-purpose AI workspace
Codex = best OpenAI coding and automation builder
Microsoft Copilot = best Microsoft 365 work assistant
Copilot Studio = best Microsoft enterprise agent builder
GitHub Copilot = best Microsoft/GitHub coding assistant
```

A practical decision rule:

```text
If the deliverable is a written explanation, SOP, memo, synthesis, or strategy document → Claude or ChatGPT.
If the deliverable is a spreadsheet/data comparison or operational workflow → ChatGPT.
If the deliverable is software, a script, a repo change, or an automation tool → Codex or Claude Code.
If the deliverable depends on Outlook, Teams, SharePoint, Word, Excel, or PowerPoint → Microsoft Copilot.
If the deliverable is a governed enterprise workflow agent → Copilot Studio.
```

---

## 3. Cross-Platform Feature Translation

This table maps similar concepts across Claude, ChatGPT, and Microsoft Copilot. The terms are not always exact one-to-one matches. They represent the closest functional equivalents.

| Capability Area | Claude Term / Pattern | ChatGPT Term / Pattern | Microsoft Term / Pattern |
|---|---|---|---|
| General assistant | Claude chat | ChatGPT | Microsoft 365 Copilot / Copilot Chat |
| Workspace for ongoing work | Claude Projects | ChatGPT Projects | Copilot Notebooks, Teams/SharePoint workspace, Microsoft 365 context |
| Reusable task workflow | Claude Skills | ChatGPT Skills, Custom GPTs, Project instructions | Copilot Studio topics, tools, actions, agent instructions |
| Specialized assistant | Claude Project, Skill, or subagent | Custom GPT, Workspace Agent, Skill | Declarative agent, Copilot Studio agent |
| Coding agent | Claude Code | Codex | GitHub Copilot |
| Coding sub-agent | Claude Code subagents | Codex tasks, specialized GPTs, Workspace Agents | GitHub Copilot coding agent / Microsoft agent patterns |
| Autonomous knowledge work | Claude Cowork | ChatGPT agent | Microsoft 365 Copilot agents / Copilot Studio agents |
| Editable/generated output space | Claude Artifacts | ChatGPT writing/code blocks, Canvas-style editing where available | Copilot Pages, Word, Loop, PowerPoint |
| File/project knowledge | Project Knowledge, uploaded files, connectors | Project files, GPT knowledge, file search, apps/connectors | SharePoint, OneDrive, Teams, Microsoft Graph, knowledge sources |
| External data/tools | Connectors, MCP | Apps, custom apps, MCP, GPT Actions | Power Platform connectors, Graph connectors, Copilot connectors |
| Memory/personalization | Claude memory/project context patterns | Memory, project context, custom instructions | Microsoft Graph/context grounding, less like personal chat memory |
| Browser/app action agent | Claude Cowork | ChatGPT agent | Copilot Studio agents, Power Automate, Microsoft 365 agents |
| Governance/admin | Team/Enterprise controls | Workspace admin controls, GPT/agent permissions | Microsoft Purview, Graph permissions, Copilot Studio governance |

---

## 4. Platform-by-Platform Overview

### 4.1 Claude

Claude is strongest as a reasoning, writing, and synthesis partner. It is especially useful when the work requires judgment, careful interpretation, long-form structure, or a polished final output.

**Best used for:**

- Executive summaries
- Deep-dive explanations
- SOPs and knowledge files
- Strategy documents
- Transcript synthesis
- Long-form writing and editing
- Complex reasoning
- Claude Code for codebase-level work
- Claude Cowork for autonomous multi-step knowledge work

**Strengths:**

| Strength | Practical Value |
|---|---|
| Strong reasoning and writing | Useful for turning messy notes into clear, executive-ready documents |
| Excellent synthesis | Helpful for meeting transcripts, operational recaps, strategic analysis, and documentation |
| Claude Code | Strong for developer workflows and codebase-level tasks |
| Claude Skills | Reusable workflows that can package instructions, examples, and code |
| Claude Code subagents | Good for task-specific coding or technical workflows |
| Claude Cowork | Designed for handing off multi-step knowledge work, especially files, documents, and research |

**Limitations:**

| Limitation | Practical Impact |
|---|---|
| Less native to Microsoft 365 | If the work lives in Outlook, Teams, SharePoint, or Excel, Microsoft Copilot may have better built-in access |
| Skills/subagents may be more technical | Powerful, but may require more setup discipline |
| Not always the easiest spreadsheet-first workflow | ChatGPT is often more convenient for quick CSV/spreadsheet analysis |
| Governance depends on plan/setup | Microsoft may be better in organizations already standardized on Microsoft controls |

**Use Claude when the question sounds like:**

> “Help me think this through, synthesize the information, and turn it into a polished output.”

---

### 4.2 ChatGPT

ChatGPT is the broadest general-purpose AI workspace. It is useful when the task combines files, analysis, writing, repeatable instructions, web research, apps/connectors, and multi-step workflows.

**Best used for:**

- File comparison and transformation
- Spreadsheet/CSV analysis
- Pricing email workflows
- Meeting minutes and action registers
- Resume/job-role tailoring
- Project-based ongoing work
- Custom GPTs for repeatable assistants
- Skills for reusable workflows
- Apps/connectors for external context
- ChatGPT agent for multi-step web/app tasks

**Strengths:**

| Strength | Practical Value |
|---|---|
| Flexible all-purpose workspace | Can handle writing, analysis, files, images, research, and planning in one place |
| Projects | Useful for grouping chats, files, and instructions under one objective |
| Custom GPTs | Good for creating reusable assistants with specific behavior, knowledge, apps, and actions |
| Skills | Reusable/shareable workflows for consistent task execution |
| File/data analysis | Strong for CSVs, spreadsheets, PDFs, and uploaded documents |
| Apps/connectors | Can connect ChatGPT to external tools and internal data sources depending on plan and setup |
| ChatGPT agent | Good for multi-step online tasks, research, site navigation, forms, and spreadsheet edits |

**Limitations:**

| Limitation | Practical Impact |
|---|---|
| Many overlapping feature names | Projects, Custom GPTs, Skills, apps, actions, agents, and memory can be confusing |
| Custom GPTs are not always the right answer | Some work is better handled by Projects, Skills, or a simple reusable prompt |
| Enterprise data access depends on configuration | Some integrations require workspace/admin setup |
| Agentic actions require review | High-impact actions should be approved and verified |
| Coding requires Codex for best results | ChatGPT can explain code, but Codex is better for implementation and repository work |

**Use ChatGPT when the question sounds like:**

> “Help me analyze, compare, create, structure, and operationalize this work.”

---

### 4.3 Codex

Codex should be treated as a separate major capability inside the OpenAI/ChatGPT ecosystem. It is not just ChatGPT with coding knowledge. Codex is the software engineering agent.

**Best used for:**

- Building scripts
- Editing codebases
- Creating repository structures
- Debugging
- Refactoring
- Writing tests
- Reviewing code
- Building internal tools
- Creating automation around repeatable workflows

**Strengths:**

| Strength | Practical Value |
|---|---|
| Purpose-built for software engineering | Better than general chat for repo/file/test workflows |
| Can work across codebases | Useful for understanding and editing multi-file projects |
| Good for automation tools | Can turn repeatable manual work into scripts or applications |
| Better fit for pull-request-style work | Useful when the final output should be committed, tested, or deployed |
| Strong implementation partner | Helpful after ChatGPT/Claude defines the process and Codex builds it |

**Limitations:**

| Limitation | Practical Impact |
|---|---|
| Overkill for one-off business writing | Do not use Codex for emails, summaries, or strategy documents |
| Requires clearer technical setup | Works best when there is a repo, tests, files, and implementation goals |
| Requires review | Code should be reviewed before production use |
| Not the default for file analysis | Use ChatGPT first for one-time spreadsheet comparison; use Codex when automating it |

**Use Codex when the question sounds like:**

> “Can you build, modify, debug, test, or maintain the code/tool for this?”

---

### 4.4 Microsoft 365 Copilot

Microsoft 365 Copilot is strongest when the work already lives in Microsoft 365. It is especially useful when grounding, permissions, email, meetings, SharePoint, OneDrive, Word, Excel, PowerPoint, or Teams are central to the workflow.

**Best used for:**

- Outlook email drafting and summarization
- Teams meeting summaries
- Word document drafting
- PowerPoint generation
- Excel assistance
- SharePoint/OneDrive knowledge search
- Permission-aware internal knowledge work
- Microsoft Graph-grounded answers

**Strengths:**

| Strength | Practical Value |
|---|---|
| Native Microsoft 365 integration | Best for Outlook, Teams, Word, Excel, PowerPoint, SharePoint, and OneDrive |
| Permission-aware grounding | Responses are based on data the user is allowed to access |
| Enterprise governance | Strong fit for organizations already using Microsoft security/compliance controls |
| Work-context awareness | Can use meeting, email, chat, calendar, and document context |
| Strong productivity integration | Works where many business users already spend their day |

**Limitations:**

| Limitation | Practical Impact |
|---|---|
| Best value depends on Microsoft 365 adoption | If work is outside Microsoft systems, other tools may be more flexible |
| Output quality depends on information architecture | Messy SharePoint/Teams/OneDrive structures can reduce answer quality |
| Less flexible for broad creative work | Claude or ChatGPT may be better for open-ended synthesis and writing |
| Customization can require admin/IT involvement | Copilot Studio, Graph connectors, and governance controls add complexity |
| Coding equivalent is GitHub Copilot, not Microsoft 365 Copilot | For code, use GitHub Copilot, Codex, or Claude Code |

**Use Microsoft Copilot when the question sounds like:**

> “Can you use my Microsoft 365 work context to help me do this?”

---

### 4.5 Microsoft Copilot Studio

Copilot Studio is the enterprise agent-building layer in the Microsoft ecosystem. It is used to create custom agents that can use business data, external systems, knowledge sources, connectors, and actions.

**Best used for:**

- Governed enterprise agents
- Internal helpdesk agents
- Policy/search agents
- Process workflow agents
- Agents connected to SharePoint, Dynamics, Power Platform, Fabric, websites, or external systems
- Business automation with approvals and controls

**Strengths:**

| Strength | Practical Value |
|---|---|
| Low-code/no-code agent builder | Enables business and technical teams to create agents without building from scratch |
| Strong enterprise data grounding | Can use Microsoft and non-Microsoft data sources |
| Connector ecosystem | Can connect agents to systems of record |
| Governance and admin controls | Strong fit for enterprise deployment |
| Works with Power Platform | Useful for combining AI with workflow automation |

**Limitations:**

| Limitation | Practical Impact |
|---|---|
| More setup than simple chat | Requires agent design, knowledge configuration, testing, permissions, and governance |
| Best in Microsoft-centric environments | Value is highest when Microsoft 365/Power Platform are already standard |
| May be excessive for personal workflows | Use ChatGPT Projects or Custom GPTs first for individual productivity use cases |

**Use Copilot Studio when the question sounds like:**

> “Can we turn this into a governed enterprise workflow or internal business agent?”

---

### 4.6 GitHub Copilot

GitHub Copilot is Microsoft/GitHub’s coding assistant and coding-agent ecosystem. It is the closest Microsoft equivalent to Codex or Claude Code.

**Best used for:**

- IDE coding support
- Code completions
- Code explanation
- Repository-level changes
- Pull request support
- Developer productivity
- GitHub-native workflows

**Strengths:**

| Strength | Practical Value |
|---|---|
| Native GitHub/IDE integration | Best fit for developers working in GitHub and editors |
| Strong code assistance | Useful for completions, explanations, and implementation |
| Fits developer workflows | Works close to where code is written and reviewed |

**Limitations:**

| Limitation | Practical Impact |
|---|---|
| Not a general business assistant | Use Microsoft 365 Copilot, ChatGPT, or Claude for non-code work |
| Less useful for operations documents | Use ChatGPT or Claude for SOPs, emails, and strategic writing |

**Use GitHub Copilot when the question sounds like:**

> “Can you help me write or maintain this code inside my developer workflow?”

---

## 5. Feature Comparison Matrix

| Feature / Need | Claude | ChatGPT | Codex | Microsoft 365 Copilot | Copilot Studio | GitHub Copilot |
|---|---|---|---|---|---|---|
| General Q&A | Strong | Strong | Limited | Strong in M365 context | Agent-specific | Code-focused |
| Deep reasoning | Very strong | Very strong | Code-focused | Moderate/strong | Depends on agent | Code-focused |
| Executive writing | Very strong | Strong | Weak | Strong in Word/Outlook | Agent-specific | Weak |
| File analysis | Strong | Very strong | Code/data files | Strong in M365 | Knowledge-source based | Code files |
| Spreadsheet comparison | Moderate | Very strong | Strong if automating | Strong in Excel | Possible with connectors | Limited |
| Meeting summaries | Strong from transcripts | Strong from transcripts | Weak | Very strong in Teams | Possible | Weak |
| Email drafting | Strong | Strong | Weak | Very strong in Outlook | Possible | Weak |
| Repeatable personal workflow | Skills/Projects | Projects, Custom GPTs, Skills | Scripts/tools | Limited unless M365 | Strong for enterprise | Weak |
| Coding | Strong via Claude Code | Moderate | Very strong | Weak | Not primary | Very strong |
| Repository work | Strong via Claude Code | Moderate | Very strong | Weak | Not primary | Very strong |
| Autonomous web/app tasks | Claude Cowork | ChatGPT agent | Coding only | M365 workflows | Strong with setup | Limited |
| Enterprise data grounding | Connectors | Apps/connectors | Repo/environment | Very strong | Very strong | GitHub/code data |
| Governance | Team/Enterprise controls | Workspace controls | Workspace/dev controls | Very strong | Very strong | Enterprise/dev controls |
| Best default for your daily ops work | Strong for writing | Very strong | Use when automating | Use when M365 context matters | Use when enterprise agent needed | Use when coding |

---

## 6. Use-Case Decision Guide for Your Workflows

### 6.1 Pricing Emails from Screenshots

**Best tool:** ChatGPT  
**Secondary option:** Claude  
**Long-term automation option:** Codex

| Stage | Recommended Tool | Why |
|---|---|---|
| Draft one pricing email | ChatGPT | Fast, flexible, good with screenshots and reusable tone |
| Standardize the workflow | ChatGPT Project, Custom GPT, or Skill | Keeps template, tone, rules, and examples in one place |
| Create reusable knowledge file | Claude or ChatGPT | Both can structure the process well |
| Build an automated generator | Codex | Turns the workflow into a script/app/tool |

**Best practice:** Start with ChatGPT prompts and examples. Once the process stabilizes, move it into a ChatGPT Project, Skill, or Custom GPT. Use Codex only if you want to automate file/screenshot-to-email generation.

---

### 6.2 Spreadsheet / CSV Pricing Comparisons

**Best tool:** ChatGPT  
**Automation option:** Codex  
**Microsoft option:** Excel Copilot / Microsoft 365 Copilot if the data lives in Excel/OneDrive/SharePoint

| Stage | Recommended Tool | Why |
|---|---|---|
| One-time comparison | ChatGPT | Strong file/data analysis |
| Repeated comparison with the same rules | ChatGPT Project or Skill | Reuses instructions and comparison logic |
| Build validation script | Codex | Automates recurring checks |
| Enterprise workflow | Copilot Studio + Excel/SharePoint connectors | Governed workflow in Microsoft environment |

**Best practice:** Use ChatGPT for analysis until the process becomes repeatable. Once the rules are stable, have Codex build a reusable comparison utility.

---

### 6.3 Meeting Minutes and Action Registers

**Best tool:** ChatGPT or Claude  
**Microsoft-native option:** Microsoft 365 Copilot in Teams

| Stage | Recommended Tool | Why |
|---|---|---|
| Transcript cleanup and summary | Claude or ChatGPT | Strong synthesis and structure |
| Action register | ChatGPT | Strong tables and operational formatting |
| Teams meeting summary | Microsoft Copilot | Native meeting context |
| Repeatable internal workflow | ChatGPT Project/Skill or Copilot Studio | Depends on where transcripts live |

**Best practice:** If the meeting is in Teams and the organization uses Microsoft 365, use Copilot for first-pass meeting context. Use ChatGPT or Claude for deeper synthesis, action registers, and polished outputs.

---

### 6.4 SOPs, Knowledge Files, and Training Guides

**Best tool:** Claude or ChatGPT

| Need | Recommended Tool | Why |
|---|---|---|
| Polished explanation | Claude | Strong prose and reasoning |
| Operational checklist | ChatGPT | Strong structure and reusable workflow formatting |
| AI knowledge file | ChatGPT or Claude | Both can create reusable instructions |
| Enterprise knowledge article | Microsoft Copilot / SharePoint + Copilot Studio | Best if publishing into Microsoft ecosystem |

**Best practice:** Use Claude for the first polished narrative, then ChatGPT to convert it into checklists, prompts, templates, markdown files, or reusable assistant instructions.

---

### 6.5 GitHub Repository Setup and Maintenance

**Best tool:** Codex or Claude Code  
**Microsoft option:** GitHub Copilot

| Need | Recommended Tool | Why |
|---|---|---|
| Understand repo organization | ChatGPT or Claude | Good for explanation and planning |
| Create folders/files/templates | Codex or Claude Code | Better for implementation |
| Debug code | Codex, Claude Code, or GitHub Copilot | Designed for code workflows |
| Maintain long-term repo quality | Codex / GitHub Copilot | Supports ongoing developer workflow |

**Best practice:** Use ChatGPT or Claude to define the repo structure and best practices. Use Codex or Claude Code to implement the structure and keep it maintained.

---

### 6.6 Resume and Job Role Analysis

**Best tool:** ChatGPT or Claude

| Need | Recommended Tool | Why |
|---|---|---|
| Role-to-resume analysis | ChatGPT | Strong comparison and ATS alignment |
| Narrative positioning | Claude | Strong writing and tone |
| Downloadable resume files | ChatGPT | Strong artifact generation workflow |
| Tracking applications | Microsoft Copilot / Excel / SharePoint if in M365 | Good for enterprise productivity workflows |

**Best practice:** Use ChatGPT for structured matching against role requirements. Use Claude for tone refinement and narrative polish.

---

## 7. Best Practices Before Choosing a Tool

Before choosing Claude, ChatGPT, Codex, or Microsoft Copilot, answer these questions:

### 7.1 What is the final deliverable?

| Deliverable | Best Tool |
|---|---|
| Email, recap, SOP, explanation | Claude or ChatGPT |
| Spreadsheet comparison | ChatGPT |
| Working script or automation | Codex or Claude Code |
| Word/Excel/PowerPoint/Outlook output | Microsoft Copilot |
| Governed enterprise agent | Copilot Studio |
| Repository change | Codex, Claude Code, or GitHub Copilot |

### 7.2 Where does the context live?

| Context Location | Best Tool |
|---|---|
| Uploaded files in the chat | ChatGPT or Claude |
| Microsoft 365: Outlook, Teams, SharePoint, OneDrive | Microsoft Copilot |
| GitHub repository | Codex, Claude Code, GitHub Copilot |
| Local desktop files/apps | Claude Cowork or ChatGPT desktop/app features where available |
| External tools and APIs | ChatGPT apps/actions, Claude connectors/MCP, Copilot Studio connectors |

### 7.3 Is the task one-time or repeatable?

| Repeatability | Recommended Approach |
|---|---|
| One-time | Use normal ChatGPT or Claude chat |
| Repeated but personal | Use ChatGPT Project, Claude Project, ChatGPT Skill, or Claude Skill |
| Repeated and team-based | Use Custom GPT, ChatGPT Workspace Agent, Claude Team setup, or Copilot Studio |
| Repeated and code-based | Use Codex or Claude Code to automate |
| Repeated and enterprise-governed | Use Copilot Studio |

### 7.4 Is the task high-risk or action-oriented?

| Risk Level | Best Practice |
|---|---|
| Low-risk drafting | ChatGPT or Claude can draft freely |
| Business-critical communication | Review before sending |
| File modification | Keep original copies and validate outputs |
| Code changes | Use tests, diffs, code review, and version control |
| External system action | Use approvals and audit trails |
| Enterprise data | Use permission-aware systems and governance controls |

### 7.5 Does governance matter?

| Governance Need | Best Tool |
|---|---|
| Personal productivity | ChatGPT or Claude |
| Team reusable assistant | Custom GPT, ChatGPT Skill, Claude Skill |
| Enterprise Microsoft environment | Microsoft Copilot / Copilot Studio |
| Developer governance | Codex with repo controls, GitHub Copilot, code review |
| Strict permissions and auditability | Microsoft Copilot / Copilot Studio / enterprise workspace controls |

---

## 8. Recommended Operating Model

For practical day-to-day use, use a layered model:

### Layer 1: Personal AI Workspace

Use **ChatGPT Projects** or **Claude Projects** for active workstreams.

Examples:

- Pricing email project
- Burger King pricing comparison project
- Meeting minutes project
- Resume/job search project
- GitHub learning project

### Layer 2: Reusable Workflow Packaging

Use **ChatGPT Skills**, **Claude Skills**, or **Custom GPTs** once a workflow becomes repeatable.

Examples:

- Pricing Email Generator Skill
- Meeting Minutes + Action Register Skill
- CSV Price Comparison Skill
- Disney Resume Tailoring GPT
- SOP Generator GPT

### Layer 3: Automation and Implementation

Use **Codex** or **Claude Code** when a workflow should become code.

Examples:

- CSV price comparison script
- PLU validation tool
- Markdown file generator
- Pricing email template automation
- GitHub repo template scaffolding

### Layer 4: Enterprise Deployment

Use **Microsoft Copilot Studio** when the workflow should be deployed to a team or organization with governance.

Examples:

- Internal menu/pricing support agent
- SharePoint-based SOP Q&A agent
- Teams-based support recap agent
- Outlook email drafting agent with approvals
- Franchisee rollout tracker agent

---

## 9. Recommended Feature Mapping for Your Future Reference

### Claude → ChatGPT → Microsoft Copilot Naming

| Claude Feature | ChatGPT Equivalent | Microsoft Equivalent |
|---|---|---|
| Claude chat | ChatGPT | Microsoft 365 Copilot Chat |
| Claude Project | ChatGPT Project | Copilot Notebook / Teams or SharePoint workspace |
| Claude Skill | ChatGPT Skill / Custom GPT / Project instructions | Copilot Studio topic/tool/action/agent instructions |
| Claude Code | Codex | GitHub Copilot |
| Claude Code subagent | Codex coding task / specialized GPT / Workspace Agent | GitHub Copilot agent / declarative agent pattern |
| Claude Cowork | ChatGPT agent | Microsoft 365 Copilot agent / Copilot Studio agent |
| Claude Artifact | ChatGPT generated document/code block | Copilot Page / Word / Loop |
| Claude Connector / MCP | ChatGPT app/custom app/MCP/GPT Action | Copilot connector / Power Platform connector / Graph connector |
| Claude memory/project context | ChatGPT memory/project context | Microsoft Graph grounding and M365 context |
| Claude hooks | External automation / developer workflow | Power Automate / Copilot Studio actions |

---

## 10. Practical “Which Tool Should I Use?” Checklist

Use this checklist before starting a task:

1. **What output do I need?**
   - Text/document → Claude or ChatGPT
   - Spreadsheet analysis → ChatGPT
   - Code/tool → Codex or Claude Code
   - Microsoft 365 artifact → Microsoft Copilot
   - Enterprise agent → Copilot Studio

2. **Where is the source context?**
   - Uploaded files → ChatGPT or Claude
   - Microsoft 365 → Microsoft Copilot
   - GitHub/repo → Codex, Claude Code, or GitHub Copilot
   - External app/API → ChatGPT apps/actions, Claude MCP, Copilot Studio connectors

3. **Is this a one-time task or a workflow?**
   - One-time → normal chat
   - Repeated → Project, Skill, or Custom GPT
   - Automated → Codex/Claude Code
   - Enterprise-governed → Copilot Studio

4. **Does it require action outside the AI chat?**
   - No → Claude/ChatGPT may be enough
   - Yes, browser/app action → ChatGPT agent or Claude Cowork
   - Yes, Microsoft workflow → Copilot Studio / Power Automate
   - Yes, code/repo action → Codex / Claude Code / GitHub Copilot

5. **How much review is required?**
   - Low risk → quick review
   - External communication → user approval
   - Pricing/data changes → validate against source files
   - Code → diff, tests, and review
   - Enterprise process → permissions, approvals, auditability

---

## 11. Recommended Setup for Sean’s Common Workstreams

| Workstream | Recommended Tooling Pattern |
|---|---|
| Pricing emails | ChatGPT Project → ChatGPT Skill or Custom GPT once stable |
| Pricing spreadsheet comparisons | ChatGPT data analysis → Codex automation if repeated |
| Menu/pricing SOPs | Claude for narrative → ChatGPT for markdown/checklists/templates |
| Meeting minutes/action registers | ChatGPT Project or Claude Project; Microsoft Copilot if source is Teams |
| GitHub repo organization | ChatGPT/Claude for planning → Codex/Claude Code for implementation |
| Resume/job tailoring | ChatGPT for structured alignment → Claude for writing polish |
| Enterprise internal agent | Copilot Studio if deployed in Microsoft ecosystem |
| Developer workflow | Codex, Claude Code, or GitHub Copilot |

---

## 12. Best-Practice Guidance for Reusable AI Assets

When creating a reusable workflow, include these sections:

```markdown
# Workflow Name

## Purpose
What this workflow is designed to accomplish.

## When to Use
The exact situations where this workflow should be used.

## Inputs Needed
Files, screenshots, links, notes, data, examples, or context required.

## Steps
The ordered process the AI should follow.

## Rules / Constraints
Formatting rules, business rules, source-of-truth rules, and exclusions.

## Output Format
The exact desired output structure.

## Validation Checklist
How to verify the output is accurate.

## Escalation / Clarifying Questions
When the AI should ask for more information.

## Examples
Good examples of input and output.
```

Use this structure for ChatGPT Skills, Claude Skills, Custom GPT instructions, Project instructions, and Copilot Studio agent instructions.

---

## 13. Common Mistakes to Avoid

| Mistake | Better Practice |
|---|---|
| Using Codex for normal email drafting | Use ChatGPT or Claude instead |
| Using Microsoft Copilot when the data is not in Microsoft 365 | Use ChatGPT, Claude, or the right connector-based setup |
| Creating a Custom GPT before the workflow is stable | Test the workflow in normal chat first |
| Automating a process before rules are clear | First document the process, examples, and exceptions |
| Treating all “agents” as the same | Separate coding agents, business agents, and knowledge-work agents |
| Ignoring permissions/governance | Use Microsoft/Copilot Studio or enterprise controls when data sensitivity matters |
| Trusting file transformations without validation | Always compare outputs against source files or known checks |
| Overbuilding for personal workflows | Use Projects/Skills before creating full enterprise agents |

---

## 14. Recommended Progression from Simple to Advanced

For any workflow, follow this maturity path:

```text
1. Manual prompt
2. Refined prompt template
3. Project with files and instructions
4. Skill or Custom GPT
5. Agent or automation
6. Enterprise-governed deployment
```

Example: Pricing Email Workflow

```text
Manual prompt: “Start Pricing Email” with screenshot
↓
Refined prompt: Standardized pricing email instructions
↓
Project: Store screenshots, examples, and email style
↓
Skill/Custom GPT: Repeatable pricing email generator
↓
Codex: Script/tool to parse files and generate drafts
↓
Copilot Studio: Enterprise agent connected to Outlook/SharePoint/workflows
```

---

## 15. Source Notes

This reference is based on the learnings from the current comparison discussion and official platform documentation. Useful official references include:

- Anthropic Claude overview: https://docs.anthropic.com/en/docs/intro-to-claude
- Anthropic Claude Code overview: https://docs.anthropic.com/en/docs/claude-code/overview
- Anthropic Claude Code Skills: https://docs.anthropic.com/en/docs/claude-code/skills
- Anthropic Claude Code subagents: https://docs.anthropic.com/en/docs/claude-code/sub-agents
- Anthropic Claude Cowork: https://www.anthropic.com/product/claude-cowork
- OpenAI ChatGPT Projects: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- OpenAI Creating and Editing GPTs: https://help.openai.com/en/articles/8554397-creating-and-editing-gpts
- OpenAI Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- OpenAI ChatGPT Agent: https://help.openai.com/en/articles/11752874-chatgpt-agent
- OpenAI Codex: https://help.openai.com/en/collections/14937394-codex
- Microsoft 365 Copilot Overview: https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-overview
- Microsoft 365 Copilot Data, Privacy, and Security: https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-privacy
- Microsoft Copilot Studio Knowledge Sources: https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio
- Microsoft Agent Builder: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents
- Microsoft Declarative Agents: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-declarative-agent

---

## 16. Bottom Line

The best platform depends on the work pattern:

- **Claude** is the best fit for careful thinking, synthesis, writing, and documentation.
- **ChatGPT** is the best fit for flexible day-to-day AI work across files, prompts, Projects, Skills, Custom GPTs, analysis, and research.
- **Codex** is the best fit when the end product is code, a script, a repository update, or an automation tool.
- **Microsoft 365 Copilot** is the best fit when the source context and output live inside Microsoft 365.
- **Copilot Studio** is the best fit when the goal is a governed enterprise agent or repeatable business process.
- **GitHub Copilot** is the best fit for developer workflows inside GitHub and IDEs.

Use the tool that matches the **deliverable**, **source context**, **repeatability**, **risk level**, and **governance requirement**. That framework will prevent overbuilding, reduce confusion between overlapping features, and help each platform’s strengths be used where they create the most value.

