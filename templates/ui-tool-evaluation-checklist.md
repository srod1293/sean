# UI Tool Evaluation Checklist

## Purpose

This checklist helps evaluate which UI, design, diagramming, or prototyping tool should be used when designing an AI-enabled product, MCP-powered workflow, dashboard, intake form, review queue, or enterprise AI interface.

Use this checklist when an AI use case needs a user-facing experience beyond a prompt, script, document, or backend tool.

---

## 1. Use Case Summary

| Field | Details |
| --- | --- |
| Use Case Name |  |
| Business Area |  |
| Primary User |  |
| Stakeholders |  |
| Date Reviewed |  |
| Reviewer |  |
| Status | Discovery / Prototype / Pilot / Production |

---

## 2. Interface Need

### What type of AI user experience is needed?

Select all that apply:

- Chat interface
- Intake form
- Dashboard
- Report generator
- Review queue
- Approval workflow
- Alert or notification
- Workflow status tracker
- Embedded assistant
- Executive briefing view
- Prototype only
- No UI needed yet

### Why is a UI needed?

Describe why this workflow needs a user-facing interface.

Examples:

- Users need a standard way to submit requests
- Users need to review AI-generated findings
- A human approval step is required
- Stakeholders need dashboard visibility
- Outputs need to be formatted for business review
- The workflow needs to be repeated across teams
- The AI output needs context, confidence notes, or source visibility

---

## 3. User and Workflow Fit

| Question | Notes |
| --- | --- |
| Who is the primary user? |  |
| Is the user technical or non-technical? |  |
| How often will the user interact with this workflow? |  |
| Does the workflow require collaboration? |  |
| Does the workflow require approval? |  |
| Does the workflow require auditability? |  |
| Does the output need to be shared with leadership? |  |
| Does the UI need to support repeatable intake or review? |  |

---

## 4. Candidate UI Tools

| Tool | Best For | Fit? | Notes |
| --- | --- | --- | --- |
| Figma | Polished product design, wireframes, clickable prototypes, design systems | Yes / No / Maybe |  |
| Penpot | Open-source or self-hostable product design and prototyping | Yes / No / Maybe |  |
| FigJam | Workshops, brainstorming, journey maps, discovery flows | Yes / No / Maybe |  |
| Excalidraw | Fast architecture sketches and informal workflow diagrams | Yes / No / Maybe |  |
| diagrams.net | Formal architecture, process, and integration diagrams | Yes / No / Maybe |  |
| Mermaid | GitHub-native diagrams inside Markdown documentation | Yes / No / Maybe |  |
| v0 or prompt-to-UI tools | Fast frontend mockups and early product concepts | Yes / No / Maybe |  |
| GitHub Markdown | Documentation-based workflow specs and diagrams | Yes / No / Maybe |  |

---

## 5. Selection Criteria

| Criteria | Importance | Notes |
| --- | --- | --- |
| Easy for business users to understand | High / Medium / Low |  |
| Supports quick prototyping | High / Medium / Low |  |
| Supports polished product design | High / Medium / Low |  |
| Supports workflow diagrams | High / Medium / Low |  |
| Supports architecture diagrams | High / Medium / Low |  |
| Supports stakeholder collaboration | High / Medium / Low |  |
| Supports version-controlled documentation | High / Medium / Low |  |
| Supports handoff to engineering | High / Medium / Low |  |
| Supports design system reuse | High / Medium / Low |  |
| Supports open-source/self-hosted needs | High / Medium / Low |  |
| Supports AI-assisted generation | High / Medium / Low |  |
| Low cost or free tier available | High / Medium / Low |  |

---

## 6. AI Product Screen Pattern

### Recommended pattern

Select one or more:

- AI use case intake screen
- MCP tool review screen
- AI output review queue
- AI risk review screen
- AI value dashboard
- Executive briefing page
- Workflow status tracker
- Human approval screen
- Embedded AI assistant
- Report generator

### Screen purpose

Describe what the screen or interface should help the user do.

### Key user actions

Examples:

- Submit request
- Upload file
- Select data source
- Review AI summary
- Approve recommendation
- Reject recommendation
- Add reviewer notes
- Escalate issue
- Export report
- Track workflow status

---

## 7. Required UI Elements

Select all that apply:

- Request title
- Business problem
- User input form
- File upload area
- Data source selector
- AI-generated summary
- Risk score
- Confidence notes
- Source references
- Findings table
- Recommended actions
- Human approval buttons
- Reviewer notes
- Status tracker
- Escalation path
- Export/download option
- Dashboard metrics
- Audit history

---

## 8. Human-in-the-Loop Review

| Question | Notes |
| --- | --- |
| Does the workflow require human approval? |  |
| Who reviews the AI output? |  |
| What must be reviewed before action? |  |
| Can the AI take action automatically? |  |
| What actions are restricted? |  |
| What happens if the reviewer rejects the output? |  |
| Is an audit trail required? |  |

---

## 9. Governance and Trust Requirements

Select all that apply:

- Show source data used
- Show confidence notes
- Show assumptions
- Show limitations
- Require human approval
- Restrict high-risk actions
- Provide audit trail
- Support access control
- Mask sensitive data
- Include manual fallback process
- Escalate uncertain outputs
- Separate facts from recommendations

---

## 10. Recommended Tool Decision

### Recommended UI/design tool

Selected tool:

### Why this tool?

Explain why this tool is the best fit.

### Secondary tool, if needed

Selected secondary tool:

### Why a secondary tool is needed

Example:

- Mermaid for GitHub documentation
- Figma for polished UI prototype
- Excalidraw for early architecture sketch
- FigJam for workshop discovery

---

## 11. Prototype Plan

| Step | Activity | Owner | Output |
| --- | --- | --- | --- |
| 1 | Define user workflow |  |  |
| 2 | Choose interface pattern |  |  |
| 3 | Create low-fidelity sketch |  |  |
| 4 | Create prototype or diagram |  |  |
| 5 | Review with stakeholders |  |  |
| 6 | Capture feedback |  |  |
| 7 | Update design |  |  |
| 8 | Decide next step |  |  |

---

## 12. Success Criteria

| Criteria | Target |
| --- | --- |
| Users understand what the AI tool does |  |
| Users understand what input is required |  |
| Users understand what the AI output means |  |
| Users can identify required review actions |  |
| Stakeholders can evaluate business value |  |
| The workflow can be repeated |  |
| The design can support pilot or build planning |  |

---

## 13. Final Recommendation

### Decision

Select one:

- Use Figma
- Use Penpot
- Use FigJam
- Use Excalidraw
- Use diagrams.net
- Use Mermaid
- Use v0 or prompt-to-UI tool
- Use GitHub Markdown only
- Combine multiple tools
- No UI needed yet

### Recommendation summary

Briefly summarize the recommended tool, interface pattern, and next step.

### Next action

Select one:

- Create workflow diagram
- Create wireframe
- Create clickable prototype
- Create Markdown documentation
- Create stakeholder review artifact
- Create dashboard mockup
- Create approval workflow concept
- Defer UI design

---

## Enterprise AI Architecture Value

This checklist supports Enterprise AI Product Solution Architecture by ensuring AI workflows are designed as usable products, not just prompts, APIs, scripts, or backend tools.

It helps connect:

- User needs
- Workflow design
- AI platform selection
- MCP/tool integration
- Human review
- Governance
- Product experience
- Measurable business value