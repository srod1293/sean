# Phase 3 - Knowledge Architecture Review Package


============================================================

SOURCE FILE: docs/ai-platforms/enterprise-ai-product-solution-architecture-capability-model.md

============================================================

# Enterprise AI Product Solution Architecture Capability Model

## Purpose

This document defines the core capability model for designing, evaluating, and scaling enterprise AI solutions.

The goal is to provide a repeatable framework for moving from business problem identification to AI-enabled product design, tool integration, governance, pilot execution, and measurable business value.

This capability model supports the broader repository by giving each AI use case a structured path from idea to implementation.

---

## Capability Model Overview

Enterprise AI Product Solution Architecture requires more than choosing an AI model or writing prompts.

A complete enterprise AI solution should account for:

- Business strategy
- User and workflow needs
- AI platform fit
- Data and context requirements
- MCP, API, or tool integration
- User interface and workflow design
- Governance, risk, and compliance
- Pilot design
- Measurement and scaling

The model below provides a practical end-to-end structure.

```mermaid
flowchart TD
    A[Business Strategy] --> B[Use Case Intake]
    B --> C[AI Product Design]
    C --> D[AI Platform Selection]
    D --> E[Data and Context Strategy]
    E --> F[MCP and Tool Integration]
    F --> G[UI and Workflow Enablement]
    G --> H[Governance and Risk Review]
    H --> I[Pilot or MVP]
    I --> J[Measurement and Scaling]
```

---

## 1. Business Strategy

### Purpose

The business strategy layer defines why the AI solution should exist.

This layer connects AI work to business outcomes, customer value, operational improvement, risk reduction, or revenue opportunity.

### Key Questions

- What business problem are we solving?
- Why does this problem matter now?
- Who is impacted by the current process?
- What business outcome would improve if AI helped with this workflow?
- Is the opportunity tied to cost reduction, speed, quality, risk reduction, growth, or customer experience?

### Example Outputs

- Business problem statement
- Strategic opportunity brief
- Success hypothesis
- Stakeholder map
- Value statement

### Enterprise AI Architect Skill Demonstrated

This shows the ability to connect AI technology to business value instead of treating AI as a standalone tool.

---

## 2. Use Case Intake

### Purpose

The use case intake layer captures the current state, desired future state, users, data needs, risks, and expected value of the AI opportunity.

This prevents teams from building AI solutions without understanding the actual workflow.

### Key Questions

- Who is the user?
- What does the current workflow look like?
- What part of the workflow is slow, inconsistent, manual, risky, or repetitive?
- What information does the user need to make a better decision?
- What should AI assist with?
- What should remain human-owned?
- What are the risks of incorrect output?

### Example Outputs

- AI use case intake form
- Current-state workflow summary
- Future-state AI-assisted workflow
- User problem statement
- Initial risk assessment

### Enterprise AI Architect Skill Demonstrated

This shows the ability to translate business needs into structured AI requirements.

---

## 3. AI Product Design

### Purpose

The AI product design layer defines how the AI solution should behave as a product or workflow.

This layer moves the idea from “AI could help” to “this is how the user will experience and use the AI capability.”

### Key Questions

- Is this a chatbot, form, workflow assistant, dashboard, report generator, or embedded feature?
- What does the user submit?
- What does the AI return?
- What decisions does the user make after receiving the output?
- Does the workflow require review, approval, escalation, or audit history?
- What is the expected user experience?

### Example Outputs

- Product brief
- Workflow map
- User journey
- Interface concept
- Output format
- Human-in-the-loop design

### Enterprise AI Architect Skill Demonstrated

This shows the ability to think beyond models and prompts into usable AI-enabled products.

---

## 4. AI Platform Selection

### Purpose

The platform selection layer determines which AI platform, model, tool, or development environment is best suited for the use case.

Not every use case belongs in the same AI tool.

### Key Questions

- Is the work exploratory, operational, technical, analytical, creative, or governed?
- Does the use case require file analysis?
- Does it require code generation?
- Does it require private enterprise data?
- Does it require external tools or APIs?
- Does the solution need to live inside an existing platform?
- Is the output one-time, repeatable, or productionized?

### Example Platform Categories

- General AI assistants
- Custom GPTs or custom assistants
- GitHub Copilot-style coding assistants
- Codex-style development agents
- Claude Code-style project agents
- MCP-enabled AI clients
- Enterprise copilots
- Internal workflow automation tools

### Example Outputs

- Platform recommendation
- Platform comparison matrix
- Tool selection rationale
- Risk and fit assessment
- Build-versus-buy recommendation

### Enterprise AI Architect Skill Demonstrated

This shows the ability to select AI platforms based on business fit, technical constraints, and operational requirements.

---

## 5. Data and Context Strategy

### Purpose

The data and context layer defines what information the AI solution needs to produce useful, accurate, and business-relevant outputs.

AI systems are only as useful as the context they can access.

### Key Questions

- What files, documents, systems, or APIs are needed?
- Is the data public, internal, confidential, regulated, or customer-specific?
- Does the AI need historical data, real-time data, or reference data?
- How will the context be retrieved?
- How will data quality be validated?
- What context should be excluded?

### Example Context Sources

- Internal documentation
- Spreadsheets and CSV files
- Public APIs
- Public company filings
- Regulatory websites
- Operational systems
- Knowledge bases
- Support tickets
- Product data
- Pricing data
- Menu data
- Customer or market data

### Example Outputs

- Context inventory
- Data source map
- API/source evaluation
- Data sensitivity review
- Retrieval strategy
- Context quality checklist

### Enterprise AI Architect Skill Demonstrated

This shows the ability to design context-aware AI systems that are grounded in useful and appropriate data.

---

## 6. MCP and Tool Integration

### Purpose

The MCP and tool integration layer defines how AI systems connect to external tools, APIs, files, and business actions.

This is where AI moves from static response generation into workflow enablement.

### Key Questions

- Does the AI need to call a tool?
- Does the AI need access to an API?
- Does the AI need to search files, systems, or databases?
- What actions should the AI be allowed to perform?
- What permissions are required?
- What should require human approval?
- What should happen if the tool fails?

### Example MCP-Style Tools

- `restaurant.analyze_menu_risk`
- `market.compare_trade_area`
- `finance.summarize_public_company`
- `regulatory.monitor_rule_changes`
- `security.check_vendor_vulnerabilities`
- `housing.evaluate_site_market`
- `supply_chain.assess_commodity_pressure`

### Example Outputs

- MCP tool contract
- Tool input/output definition
- API integration plan
- Permission model
- Error-handling plan
- Human approval rules
- Tool success metrics

### Enterprise AI Architect Skill Demonstrated

This shows the ability to design AI-accessible tools as governed business capabilities.

---

## 7. UI and Workflow Enablement

### Purpose

The UI and workflow enablement layer defines how users interact with the AI solution.

Even powerful AI tools fail if the user experience is unclear, hard to trust, or difficult to adopt.

### Key Questions

- How does the user start the workflow?
- What information do they provide?
- What does the AI output look like?
- Where does the output go next?
- Does the user need a summary, recommendation, dashboard, checklist, or approval queue?
- What should be visible to business users versus technical users?

### Example UI Patterns

- AI use case intake form
- Chat-based assistant
- Analysis dashboard
- Review queue
- Approval workflow
- Executive briefing page
- Exception report
- Deployment readiness tracker
- Risk scoring panel

### Example Tools

- Figma
- Penpot
- FigJam
- Excalidraw
- diagrams.net
- Mermaid
- v0
- GitHub Markdown

### Example Outputs

- UI concept
- Workflow diagram
- Wireframe notes
- Prototype plan
- User interaction model
- Human review process

### Enterprise AI Architect Skill Demonstrated

This shows the ability to turn AI capabilities into usable product experiences.

---

## 8. Governance and Risk Review

### Purpose

The governance layer ensures the AI solution is safe, explainable, auditable, and appropriate for enterprise use.

This is especially important when AI interacts with business-critical data, customer information, financial decisions, security workflows, or operational processes.

### Key Questions

- What data is being used?
- Is sensitive or confidential information involved?
- What are the risks of incorrect output?
- Who reviews the output?
- Is there an audit trail?
- Are permissions clearly defined?
- Can the AI take action, or only recommend action?
- What compliance or policy concerns exist?

### Example Risk Areas

- Privacy
- Security
- Data leakage
- Hallucination
- Incorrect recommendations
- Unauthorized actions
- Bias or unfair treatment
- Lack of auditability
- Poor source quality
- Overreliance on automation

### Example Outputs

- Governance checklist
- Risk rating
- Human approval model
- Access control notes
- Auditability requirements
- Escalation path
- Go/no-go recommendation

### Enterprise AI Architect Skill Demonstrated

This shows the ability to design enterprise AI responsibly and sustainably.

---

## 9. Pilot or MVP

### Purpose

The pilot layer defines how the AI solution will be tested before broader rollout.

A pilot should prove business value, usability, technical feasibility, and risk controls.

### Key Questions

- What is the smallest useful version of the solution?
- Who will test it?
- What workflow will it support?
- What data will be used?
- What success metrics will be tracked?
- What risks need to be monitored?
- What feedback loop will improve the solution?

### Example Outputs

- Pilot plan
- MVP scope
- Test user group
- Success metrics
- Feedback log
- Risk observations
- Pilot retrospective

### Enterprise AI Architect Skill Demonstrated

This shows the ability to move from concept to practical implementation without overbuilding.

---

## 10. Measurement and Scaling

### Purpose

The measurement and scaling layer determines whether the AI solution should be expanded, revised, paused, or retired.

AI solutions should be measured by business value, not novelty.

### Key Questions

- Did the solution save time?
- Did it improve quality?
- Did it reduce risk?
- Did users adopt it?
- Did it improve decision-making?
- Did it reduce manual work?
- Is the workflow repeatable?
- Can the pattern be reused elsewhere?

### Example Metrics

- Time saved
- Error reduction
- Cycle time reduction
- Adoption rate
- User satisfaction
- Risk reduction
- Review consistency
- Cost avoidance
- Revenue influence
- Decision quality
- Reuse potential

### Example Outputs

- Measurement dashboard
- KPI summary
- Lessons learned
- Scale recommendation
- Reusable pattern documentation
- Roadmap update

### Enterprise AI Architect Skill Demonstrated

This shows the ability to connect AI delivery to measurable enterprise outcomes.

---

## Practical Application

This capability model can be applied to many types of enterprise AI use cases.

Examples include:

| Use Case | Primary Value |
| --- | --- |
| Restaurant menu risk analyzer | Reduce pricing, menu, and deployment risk |
| Public company AI briefing | Improve research and decision support |
| Regulatory change monitor | Improve compliance readiness |
| Vendor risk review assistant | Strengthen third-party risk review |
| AI use case intake assistant | Standardize AI opportunity evaluation |
| Support ticket summarization | Improve support efficiency |
| Product requirements assistant | Improve product discovery and documentation |
| Executive briefing generator | Improve leadership communication |

---

## How This Supports AI Job Roles

This capability model demonstrates marketable skills for enterprise AI roles because it shows the ability to:

- Translate business problems into AI opportunities
- Structure AI use case discovery
- Compare platforms and recommend fit-for-purpose solutions
- Design AI tools that connect to data, APIs, and business systems
- Apply MCP and tool integration thinking
- Include governance, risk, and human approval models
- Design user-facing AI workflows
- Define measurable business outcomes
- Move from concept to pilot and scale

This is relevant to roles such as:

- Enterprise AI Product Solution Architect
- AI Solutions Architect
- AI Product Manager
- AI Platform Product Manager
- Agentic Workflow Architect
- Business Systems Analyst, AI
- AI Program Manager
- Digital Transformation Architect

---

## Summary

Enterprise AI Product Solution Architecture is the discipline of turning business problems into safe, useful, measurable, and repeatable AI-enabled workflows.

This capability model provides the foundation for the rest of the repository.

It connects:

- Strategy
- Use case discovery
- Product design
- Platform selection
- Data and context architecture
- MCP and tool integration
- UI design
- Governance
- Pilot execution
- Measurable business value

The rest of this repository builds reusable templates, examples, and case studies around this model.


============================================================

SOURCE FILE: docs/career-development/career-development-log.md

============================================================

# Career Development Log

A chronological index of approved career-development records.

| Date Completed | Lesson or Record | Provider | Primary Career Domain | Status |
|---|---|---|---|---|
| 2026-07-25 | [Claude Fable 5 Review: Model Evaluation, Task Fit, and Long-Horizon Work](../../docs/career-development/training/2026/2026-07-25-claude-fable-5-model-evaluation-and-task-fit.md) | How I AI | AI model evaluation | completed |
| 2026-07-25 | [Computer and Browser Use in Codex: Hands-Free AI Workflows](../../docs/career-development/training/2026/2026-07-25-codex-browser-and-computer-use-hands-free-workflows.md) | How I AI | AI workflow automation | completed |
| 2026-07-25 | [A Complete Beginner's Guide to Coding with AI: From PRD to First Lines of Code](../../docs/career-development/training/2026/2026-07-25-beginners-guide-to-ai-assisted-coding-from-prd-to-code.md) | How I AI | AI-assisted prototyping | completed |
| 2026-07-23 | [Claude Skills Explained: How to Create Reusable AI Workflows](../../docs/career-development/training/2026/2026-07-23-claude-skills-explained-reusable-ai-workflows.md) | How I AI | AI workflow design | completed |
| 2026-07-20 | [AI Product Development: Technical Feasibility and Prototyping](../../docs/career-development/training/2026/2026-07-20-ai-product-development-technical-feasibility-and-prototyping.md) | LinkedIn Learning | AI product development | completed |
| 2026-06-25 | [15 Claude Tips for Everyday Data Analysis](../../docs/career-development/training/2026/2026-06-25-15-claude-tips-for-everyday-data-analysis.md) | LinkedIn Learning | AI-assisted data analysis | completed |
| 2026-06-24 | [Claude Cowork 7-Day Challenge: Find Practical AI Use Cases That Deliver](../../docs/career-development/training/2026/2026-06-24-claude-cowork-7-day-challenge-find-practical-ai-use-cases-that-deliver.md) | LinkedIn Learning | AI use-case discovery | completed |
| 2026-06-24 | [Nano Tips for Using Anthropic's Claude AI with Lachezar Arabadzhiev](../../docs/career-development/training/2026/2026-06-24-nano-tips-for-using-anthropics-claude-ai.md) | LinkedIn Learning | AI-enabled productivity | completed |
| 2025-11-19 | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | LinkedIn Learning | personal branding | completed |
| 2025-09-26 | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | LinkedIn Learning | adaptability | completed |
| 2025-09-26 | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/2025-09-26-strengthen-decision-making-with-generative-ai.md) | LinkedIn Learning | decision-making | completed |
| 2025-09-08 | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | LinkedIn Learning | prompt engineering | completed |
| 2025-09-04 | [Amplify Your Critical Thinking with Generative AI](../../docs/career-development/training/2025/2025-09-04-amplify-your-critical-thinking-with-generative-ai.md) | LinkedIn Learning | critical thinking | completed |
| 2025-09-04 | [Nano Tips for Using ChatGPT for Business with Rachel Woods](../../docs/career-development/training/2025/2025-09-04-nano-tips-for-using-chatgpt-for-business.md) | LinkedIn Learning | AI for business | completed |
| 2025-09-03 | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | LinkedIn Learning | professional communication | completed |
| 2025-08-28 | [Automating Your Work with Custom GPTs (No Code Required) (2025)](../../docs/career-development/training/2025/2025-08-28-automating-your-work-with-custom-gpts-no-code-required-2025.md) | LinkedIn Learning | AI-enabled productivity | completed |
| 2025-08-27 | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | LinkedIn Learning | AI-enabled productivity | completed |
| 2025-07-22 | [AI Chat Prompts for Business Analysis](../../docs/career-development/training/2025-07-22-ai-chat-prompts-for-business-analysis.md) | LinkedIn Learning | AI for business analysis | completed |
| 2025-03-14 | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | LinkedIn Learning | AI engineering | completed |
| 2025-02-12 | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | LinkedIn Learning | critical thinking | completed |
| 2025-02-12 | [The 10 Essentials of Influence and Persuasion](../../docs/career-development/training/2025-02-12-the-10-essentials-of-influence-and-persuasion.md) | LinkedIn Learning | persuasion | completed |
| 2025-02-12 | [Developing Business Acumen (2016)](../../docs/career-development/training/2025-02-12-developing-business-acumen-2016.md) | LinkedIn Learning | business acumen | completed |
| 2025-02-12 | [Mastering Self-Leadership](../../docs/career-development/training/2025-02-12-mastering-self-leadership.md) | LinkedIn Learning | self-leadership | completed |
| 2025-02-12 | [Leading without Formal Authority (2021)](../../docs/career-development/training/2025-02-12-leading-without-formal-authority-2021.md) | LinkedIn Learning | informal leadership | completed |
| 2025-02-11 | [Building Creative Organizations](../../docs/career-development/training/2025-02-11-building-creative-organizations.md) | LinkedIn Learning | organizational leadership | completed |
| 2025-02-11 | [Creativity Boot Camp 2: Creative Fuel](../../docs/career-development/training/2025-02-11-creativity-boot-camp-2-creative-fuel.md) | LinkedIn Learning | creativity | completed |
| 2025-02-11 | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/2025-02-11-creativity-generate-ideas-in-greater-quantity-and-quality.md) | LinkedIn Learning | creativity | completed |
| 2025-02-11 | [Enhancing Team Innovation](../../docs/career-development/training/2025-02-11-enhancing-team-innovation.md) | LinkedIn Learning | team innovation | completed |
| 2025-02-11 | [Jeff Dyer on Innovation](../../docs/career-development/training/2025-02-11-jeff-dyer-on-innovation.md) | LinkedIn Learning | innovation | completed |
| 2025-02-11 | [Unlock Your Team's Creativity](../../docs/career-development/training/2025-02-11-unlock-your-teams-creativity.md) | LinkedIn Learning | team creativity | completed |
| 2025-02-10 | [Thinking Creatively](../../docs/career-development/training/2025-02-10-thinking-creatively.md) | LinkedIn Learning | creativity | completed |
| 2025-02-10 | [Communicating about Culturally Sensitive Issues](../../docs/career-development/training/2025-02-10-communicating-about-culturally-sensitive-issues.md) | LinkedIn Learning | cross-cultural communication | completed |
| 2025-02-10 | [Communicating with Emotional Intelligence](../../docs/career-development/training/2025-02-10-communicating-with-emotional-intelligence.md) | LinkedIn Learning | emotional intelligence | completed |
| 2025-02-07 | [Digital Body Language](../../docs/career-development/training/2025-02-07-digital-body-language.md) | LinkedIn Learning | digital communication | completed |
| 2025-02-07 | [Influencing Others (2019)](../../docs/career-development/training/2025-02-07-influencing-others-2019.md) | LinkedIn Learning | influence | completed |
| 2025-02-05 | [Conflict Resolution Foundations](../../docs/career-development/training/2025-02-05-conflict-resolution-foundations.md) | LinkedIn Learning | conflict resolution | completed |
| 2025-02-05 | [Developing a Feedback Mindset to Accelerate Your Career](../../docs/career-development/training/2025-02-05-developing-a-feedback-mindset-to-accelerate-your-career.md) | LinkedIn Learning | career development | completed |
| 2025-02-04 | [Communicating with Confidence](../../docs/career-development/training/2025-02-04-communicating-with-confidence.md) | LinkedIn Learning | communication | completed |
| 2025-02-04 | [Effective Listening (2019)](../../docs/career-development/training/2025-02-04-effective-listening-2019.md) | LinkedIn Learning | active listening | completed |
| 2025-02-03 | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | LinkedIn Learning | AI-assisted data analysis | completed |
| 2025-02-03 | [Prompting ChatGPT with Multimodal Techniques](../../docs/career-development/training/2025-02-03-prompting-chatgpt-with-multimodal-techniques.md) | LinkedIn Learning | multimodal AI | completed |
| 2025-02-03 | [Multimodal Prompting with Google's Project Gemini](../../docs/career-development/training/2025-02-03-multimodal-prompting-with-googles-project-gemini.md) | LinkedIn Learning | multimodal AI | completed |
| 2025-02-03 | [Mitigating Prompt Injection and Prompt Hacking](../../docs/career-development/training/2025-02-03-mitigating-prompt-injection-and-prompt-hacking.md) | LinkedIn Learning | AI security | completed |
| 2025-02-03 | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | LinkedIn Learning | prompt engineering | completed |
| 2025-02-03 | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | LinkedIn Learning | prompt engineering | completed |
| 2025-02-03 | [Prompt Engineering: How to Talk to the AIs](../../docs/career-development/training/2025-01-02-prompt-engineering-how-to-talk-to-the-ais.md) | LinkedIn Learning | prompt engineering | completed |
| 2025-01-31 | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | LinkedIn Learning | data management | completed |
| 2025-01-30 | [Learning Data Science: Understanding the Basics](../../docs/career-development/training/2025-01-30-learning-data-science-understanding-the-basics.md) | LinkedIn Learning | data science | completed |
| 2025-01-30 | [Managing Projects with Microsoft 365](../../docs/career-development/training/2025-01-30-managing-projects-with-microsoft-365.md) | LinkedIn Learning | project management | completed |
| 2025-01-30 | [Project Management Foundations: Requirements](../../docs/career-development/training/2025-01-30-project-management-foundations-requirements.md) | LinkedIn Learning | requirements management | completed |
| 2025-01-29 | [Business Analyst and Project Manager Collaboration (2018)](../../docs/career-development/training/2025-01-29-business-analyst-and-project-manager-collaboration-2018.md) | LinkedIn Learning | cross-team collaboration | completed |
| 2025-01-29 | [Requirements Elicitation for Business Analysis: Stakeholder Conversations](../../docs/career-development/training/2025-01-29-requirements-elicitation-for-business-analysis-stakeholder-conversations.md) | LinkedIn Learning | requirements elicitation | completed |
| 2025-01-29 | [Business Analysis Foundations: Business Process Modeling](../../docs/career-development/training/2025-01-29-business-analysis-foundations-business-process-modeling.md) | LinkedIn Learning | business process management | completed |
| 2025-01-28 | [Business Benefits Realization Foundations](../../docs/career-development/training/2025-01-28-business-benefits-realization-foundations.md) | LinkedIn Learning | benefits realization | completed |
| 2025-01-28 | [How to Be Both Assertive and Likable](../../docs/career-development/training/2025-01-28-how-to-be-both-assertive-and-likable.md) | LinkedIn Learning | negotiation | completed |
| 2025-01-28 | [Negotiating with Agility](../../docs/career-development/training/2025-01-28-negotiating-with-agility.md) | LinkedIn Learning | negotiation | completed |
| 2025-01-27 | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | LinkedIn Learning | agile business analysis | completed |
| 2025-01-27 | [How to Prepare for Your Negotiations](../../docs/career-development/training/2025-01-27-how-to-prepare-for-your-negotiations.md) | LinkedIn Learning | negotiation | completed |
| 2025-01-23 | [Negotiation Foundations](../../docs/career-development/training/2025-01-23-negotiation-foundations.md) | LinkedIn Learning | communication | completed |
| 2025-01-23 | [When Negotiation's about More than Money: How to Negotiate (Almost) Anything](../../docs/career-development/training/2025-01-23-when-negotiations-about-more-than-money.md) | LinkedIn Learning | negotiation | completed |
| 2025-01-14 | [What Is Business Analysis?](../../docs/career-development/training/2025-01-14-what-is-business-analysis.md) | LinkedIn Learning | business analysis | completed |
| 2025-01-13 | [Strategic Negotiation](../../docs/career-development/training/2025-01-13-strategic-negotiation.md) | LinkedIn Learning | negotiation | completed |
| 2025-01-08 | [Improving Your Judgment for Better Decision-Making](../../docs/career-development/training/2025-01-08-improving-your-judgment-for-better-decision-making.md) | LinkedIn Learning | decision-making | completed |
| 2025-01-08 | [Making Quick Decisions](../../docs/career-development/training/2025-01-08-making-quick-decisions.md) | LinkedIn Learning | decision-making | completed |
| 2025-01-08 | [The Six Biases of Decision-Making](../../docs/career-development/training/2025-01-08-six-biases-of-decision-making.md) | LinkedIn Learning | decision-making | completed |
| unknown | [Northstar Markets: Bounded Codex Browser Workflow and Agent-Assisted QA](../../docs/career-development/applied-learning/northstar-markets-codex-browser-workflow.md) | Self-directed project with OpenAI Codex assistance | AI workflow automation | applied |
| unknown | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Self-directed project with OpenAI ChatGPT assistance | AI product development | applied |

<!-- Add newest approved records at the top. -->


============================================================

SOURCE FILE: docs/career-development/skills-index.md

============================================================

# Skills Index

This index links demonstrated or strengthened skills to supporting career-development records.

| Skill | Category | Evidence | Status | Last Updated |
|---|---|---|---|---|
| AI product prototyping | Product development | [AI Product Development: Technical Feasibility and Prototyping](../../docs/career-development/training/2026/2026-07-20-ai-product-development-technical-feasibility-and-prototyping.md) | Strengthened through completed training; certificate scope only | 2026-07-20 |
| AI software development | Software and APIs | [AI Product Development: Technical Feasibility and Prototyping](../../docs/career-development/training/2026/2026-07-20-ai-product-development-technical-feasibility-and-prototyping.md) | Strengthened through completed training; certificate scope only | 2026-07-20 |
| AI product technical-feasibility awareness | Product strategy | [AI Product Development: Technical Feasibility and Prototyping](../../docs/career-development/training/2026/2026-07-20-ai-product-development-technical-feasibility-and-prototyping.md) | Strengthened through completed training; certificate scope only | 2026-07-20 |
| Adaptive mindset development | Leadership and self-management | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | Strengthened through completed training | 2025-09-26 |
| Change self-reflection | Leadership and self-management | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | Strengthened through completed training | 2025-09-26 |
| Intentional agency | Leadership and self-management | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | Strengthened through completed training | 2025-09-26 |
| Learning-to-unlearn | Learning and development | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | Strengthened through completed training | 2025-09-26 |
| Uncertainty tolerance | Leadership and self-management | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | Strengthened through completed training | 2025-09-26 |
| Adaptive action planning | Career management | [Building an Adaptability Mindset in the Age of AI](../../docs/career-development/training/2025-09-26-building-an-adaptability-mindset-in-the-age-of-ai.md) | Strengthened through completed training | 2025-09-26 |
| Contextual prompt design | Prompt engineering | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| Persona-based prompt design | Prompt engineering | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| Prompt refactoring and iterative refinement | Prompt engineering | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| Complex-task decomposition for AI workflows | AI and automation | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| Socratic prompt design | Prompt engineering | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| AI output-format specification | Prompt engineering | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| ChatGPT custom-instruction design | Prompt engineering | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| AI response evaluation | Quality assurance | [Prompt Engineering with ChatGPT](../../docs/career-development/training/2025/2025-09-08-prompt-engineering-with-chatgpt.md) | Strengthened through completed training | 2025-09-08 |
| AI-assisted professional communication | Communication and influence | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| Audience-aware prompt design | Prompt engineering | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI-assisted email drafting and refinement | Communication and influence | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI-assisted presentation development | Communication and influence | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI-assisted meeting preparation | Communication and influence | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI-assisted conversation rehearsal | Communication and influence | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI-assisted negotiation preparation | Communication and influence | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI communication output verification | Quality assurance | [Amplify Your Communication Skills with Generative AI](../../docs/career-development/training/2025/2025-09-03-amplify-your-communication-skills-with-generative-ai.md) | Strengthened through completed training | 2025-09-03 |
| AI task allocation | AI and automation | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| CREATE prompt framework | Prompt engineering | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| Reusable prompt variable design | Prompt engineering | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| Prompt-library governance | Workflow governance | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| AI-assisted project-plan drafting | Project management | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| AI-assisted argument analysis | Critical thinking | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| Decision-maker motivation analysis | Communication and influence | [How to Boost Your Productivity with AI Tools (2023)](../../docs/career-development/training/2025/2025-08-27-how-to-boost-your-productivity-with-ai-tools-2023.md) | Strengthened through completed training | 2025-08-27 |
| AI engineering adaptability | AI architecture | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| Semantic Kernel orchestration | Software and APIs | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| Embedding-based context grounding | AI architecture | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| AI application observability | Quality assurance | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| Responsible AI system design | Security and governance | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| Narrative-driven prompt design | Prompt engineering | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| Multi-agent orchestration | AI and automation | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| Agent-oriented role design | AI and automation | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| AI engineering change leadership | Leadership | [AI Engineering Essentials: Navigating the Tech Revolution](../../docs/career-development/training/2025/2025-03-14-ai-engineering-essentials-navigating-the-tech-revolution.md) | Strengthened through completed training | 2025-03-14 |
| AI-assisted Excel formula generation | Data and analytics | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted Excel troubleshooting | Data and analytics | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted DAX measure generation | Business intelligence | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted Power Query M code generation | Data and analytics | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted VBA automation | AI and automation | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| AI-generated Excel formula and code validation | Quality assurance | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted data preparation and EDA | Data and analytics | [Excel and ChatGPT: Data Analysis Power Tips](../../docs/career-development/training/2025/2025-02-03-excel-and-chatgpt-data-analysis-power-tips.md) | Strengthened through completed training | 2025-02-03 |
| Reflective skepticism | Critical thinking | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Intuition reliability assessment | Strategy and decision-making | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Counterfactual analysis | Strategy and decision-making | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Decision-process evaluation | Strategy and decision-making | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Logical-fallacy detection | Critical thinking | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Reference-class forecasting | Project management | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Critical inquiry question design | Communication and influence | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| Critical-thinking workshop facilitation | Facilitation | [Critical Thinking for Better Judgment and Decision-Making](../../docs/career-development/training/2025-02-12-critical-thinking-for-better-judgment-and-decision-making.md) | Strengthened through completed training | 2025-02-12 |
| AI prompting for business analysis | Prompt engineering | [AI Chat Prompts for Business Analysis](../../docs/career-development/training/2025-07-22-ai-chat-prompts-for-business-analysis.md) | Strengthened through completed training | 2025-07-22 |
| AI-assisted stakeholder analysis | Business analysis | [AI Chat Prompts for Business Analysis](../../docs/career-development/training/2025-07-22-ai-chat-prompts-for-business-analysis.md) | Strengthened through completed training | 2025-07-22 |
| AI-assisted requirements and test planning | Business analysis | [AI Chat Prompts for Business Analysis](../../docs/career-development/training/2025-07-22-ai-chat-prompts-for-business-analysis.md) | Strengthened through completed training | 2025-07-22 |
| Privacy-aware generative AI use | Security and governance | [AI Chat Prompts for Business Analysis](../../docs/career-development/training/2025-07-22-ai-chat-prompts-for-business-analysis.md) | Strengthened through completed training | 2025-07-22 |
| Prompt engineering fundamentals | Prompt engineering | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | Strengthened through completed training | 2025-02-03 |
| Tokenization concepts | AI literacy | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | Strengthened through completed training | 2025-02-03 |
| Few-shot prompt design | Prompt engineering | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | Strengthened through completed training | 2025-02-03 |
| Multimodal prompt design | Prompt engineering | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | Strengthened through completed training | 2025-02-03 |
| Generative AI capability evaluation | AI literacy | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | Strengthened through completed training | 2025-02-03 |
| Responsible generative AI use | Security and governance | [Introduction to Prompt Engineering for Generative AI](../../docs/career-development/training/2025-02-03-introduction-to-prompt-engineering-for-generative-ai.md) | Strengthened through completed training | 2025-02-03 |
| Voice-based AI prompting | Prompt engineering | [Prompting ChatGPT with Multimodal Techniques](../../docs/career-development/training/2025-02-03-prompting-chatgpt-with-multimodal-techniques.md) | Strengthened through completed training | 2025-02-03 |
| File-grounded AI prompting | Prompt engineering | [Prompting ChatGPT with Multimodal Techniques](../../docs/career-development/training/2025-02-03-prompting-chatgpt-with-multimodal-techniques.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted image interpretation | AI literacy | [Prompting ChatGPT with Multimodal Techniques](../../docs/career-development/training/2025-02-03-prompting-chatgpt-with-multimodal-techniques.md) | Strengthened through completed training | 2025-02-03 |
| AI-assisted data visualization | Data and analytics | [Prompting ChatGPT with Multimodal Techniques](../../docs/career-development/training/2025-02-03-prompting-chatgpt-with-multimodal-techniques.md) | Strengthened through completed training | 2025-02-03 |
| AI-generated Python review | Quality assurance | [Prompting ChatGPT with Multimodal Techniques](../../docs/career-development/training/2025-02-03-prompting-chatgpt-with-multimodal-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Gemini model capability comparison | AI literacy | [Multimodal Prompting with Google's Project Gemini](../../docs/career-development/training/2025-02-03-multimodal-prompting-with-googles-project-gemini.md) | Strengthened through completed training | 2025-02-03 |
| Google AI Studio prototyping | AI and automation | [Multimodal Prompting with Google's Project Gemini](../../docs/career-development/training/2025-02-03-multimodal-prompting-with-googles-project-gemini.md) | Strengthened through completed training | 2025-02-03 |
| Multimodal application prototyping | AI and automation | [Multimodal Prompting with Google's Project Gemini](../../docs/career-development/training/2025-02-03-multimodal-prompting-with-googles-project-gemini.md) | Strengthened through completed training | 2025-02-03 |
| AI-generated sample code adaptation | Software and APIs | [Multimodal Prompting with Google's Project Gemini](../../docs/career-development/training/2025-02-03-multimodal-prompting-with-googles-project-gemini.md) | Strengthened through completed training | 2025-02-03 |
| Local-versus-cloud model selection | AI architecture | [Multimodal Prompting with Google's Project Gemini](../../docs/career-development/training/2025-02-03-multimodal-prompting-with-googles-project-gemini.md) | Strengthened through completed training | 2025-02-03 |
| Prompt injection threat recognition | Security and governance | [Mitigating Prompt Injection and Prompt Hacking](../../docs/career-development/training/2025-02-03-mitigating-prompt-injection-and-prompt-hacking.md) | Strengthened through completed training | 2025-02-03 |
| Adversarial prompt filtering | Security and governance | [Mitigating Prompt Injection and Prompt Hacking](../../docs/career-development/training/2025-02-03-mitigating-prompt-injection-and-prompt-hacking.md) | Strengthened through completed training | 2025-02-03 |
| Constrained AI input design | AI and automation | [Mitigating Prompt Injection and Prompt Hacking](../../docs/career-development/training/2025-02-03-mitigating-prompt-injection-and-prompt-hacking.md) | Strengthened through completed training | 2025-02-03 |
| Trusted and untrusted instruction separation | AI security | [Mitigating Prompt Injection and Prompt Hacking](../../docs/career-development/training/2025-02-03-mitigating-prompt-injection-and-prompt-hacking.md) | Strengthened through completed training | 2025-02-03 |
| LLM-assisted adversarial input screening | AI security | [Mitigating Prompt Injection and Prompt Hacking](../../docs/career-development/training/2025-02-03-mitigating-prompt-injection-and-prompt-hacking.md) | Strengthened through completed training | 2025-02-03 |
| Reference-grounded prompt design | Prompt engineering | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Zero-shot prompt design | Prompt engineering | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Chain-of-thought prompt design | Prompt engineering | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Tree-of-thought prompt design | Prompt engineering | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Generated knowledge prompting | Prompt engineering | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Directional stimulus prompting | Prompt engineering | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Chain-of-density summarization | Documentation | [Advanced Prompt Engineering Techniques](../../docs/career-development/training/2025-02-03-advanced-prompt-engineering-techniques.md) | Strengthened through completed training | 2025-02-03 |
| Prompt template design | Prompt engineering | [Prompt Engineering: How to Talk to the AIs](../../docs/career-development/training/2025-01-02-prompt-engineering-how-to-talk-to-the-ais.md) | Strengthened through completed training | 2025-01-02 |
| Prompt QA and regression testing | Quality assurance | [Prompt Engineering: How to Talk to the AIs](../../docs/career-development/training/2025-01-02-prompt-engineering-how-to-talk-to-the-ais.md) | Strengthened through completed training | 2025-01-02 |
| AI response variability management | AI literacy | [Prompt Engineering: How to Talk to the AIs](../../docs/career-development/training/2025-01-02-prompt-engineering-how-to-talk-to-the-ais.md) | Strengthened through completed training | 2025-01-02 |
| AI source verification | Critical thinking | [Prompt Engineering: How to Talk to the AIs](../../docs/career-development/training/2025-01-02-prompt-engineering-how-to-talk-to-the-ais.md) | Strengthened through completed training | 2025-01-02 |
| Tool-use instruction design | Prompt engineering | [Prompt Engineering: How to Talk to the AIs](../../docs/career-development/training/2025-01-02-prompt-engineering-how-to-talk-to-the-ais.md) | Strengthened through completed training | 2025-01-02 |
| Microsoft 365 data management | Data and analytics | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | Strengthened through completed training | 2025-01-31 |
| Microsoft Forms | Data collection | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | Strengthened through completed training | 2025-01-31 |
| Power Automate workflow development | AI and automation | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | Strengthened through completed training | 2025-01-31 |
| Excel PivotTable analysis | Data and analytics | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | Strengthened through completed training | 2025-01-31 |
| XLOOKUP data integration | Data and analytics | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | Strengthened through completed training | 2025-01-31 |
| Power BI data modeling and visualization | Business intelligence | [Managing Data with Microsoft 365](../../docs/career-development/training/2025-01-31-managing-data-with-microsoft-365.md) | Strengthened through completed training | 2025-01-31 |
| Agile requirements analysis | Business analysis | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Backlog refinement | Product development | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| User story development | Product development | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Acceptance-criteria development | Quality assurance | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Story slicing | Product development | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Lightweight requirements modeling | Business analysis | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| MVP definition | Product strategy | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Experiment design | Product strategy | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Value-stream analysis | Process improvement | [Agile Requirements Foundations](../../docs/career-development/training/2025-01-27-agile-requirements-foundations.md) | Strengthened through completed training | 2025-01-27 |
| Personal brand strategy | Career management | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | Strengthened through completed training | 2025-11-19 |
| LinkedIn profile positioning | Career management | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | Strengthened through completed training | 2025-11-19 |
| Sustainable content planning | Communication and influence | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | Strengthened through completed training | 2025-11-19 |
| Introvert-friendly networking | Career management | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | Strengthened through completed training | 2025-11-19 |
| Professional visibility planning | Communication and influence | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | Strengthened through completed training | 2025-11-19 |
| Authentic AI-assisted communication | AI and automation | [Personal Branding Strategies for People Who Hate the Spotlight with Goldie Chan](../../docs/career-development/training/2025-11-19-personal-branding-strategies-for-people-who-hate-the-spotlight.md) | Strengthened through completed training | 2025-11-19 |
| Innovation role mapping | Leadership | [Enhancing Team Innovation](../../docs/career-development/training/undated-enhancing-team-innovation.md) | Strengthened through completed training | unknown |
| Psychological flexibility | Leadership and self-management | [Enhancing Team Innovation](../../docs/career-development/training/undated-enhancing-team-innovation.md) | Strengthened through completed training | unknown |
| Strengths-based collaboration | Leadership | [Enhancing Team Innovation](../../docs/career-development/training/undated-enhancing-team-innovation.md) | Strengthened through completed training | unknown |
| Inclusive idea evaluation | Creativity and innovation | [Enhancing Team Innovation](../../docs/career-development/training/undated-enhancing-team-innovation.md) | Strengthened through completed training | unknown |
| Innovation charter development | Facilitation | [Enhancing Team Innovation](../../docs/career-development/training/undated-enhancing-team-innovation.md) | Strengthened through completed training | unknown |
| Experimentation and reflection | Creativity and innovation | [Enhancing Team Innovation](../../docs/career-development/training/undated-enhancing-team-innovation.md) | Strengthened through completed training | unknown |
| Creative meeting design | Facilitation | [Unlock Your Team's Creativity](../../docs/career-development/training/undated-unlock-your-teams-creativity.md) | Strengthened through completed training | unknown |
| Forced-connections facilitation | Creativity and innovation | [Unlock Your Team's Creativity](../../docs/career-development/training/undated-unlock-your-teams-creativity.md) | Strengthened through completed training | unknown |
| Provocative questioning | Communication and influence | [Unlock Your Team's Creativity](../../docs/career-development/training/undated-unlock-your-teams-creativity.md) | Strengthened through completed training | unknown |
| Structured wild-idea evaluation | Strategy and decision-making | [Unlock Your Team's Creativity](../../docs/career-development/training/undated-unlock-your-teams-creativity.md) | Strengthened through completed training | unknown |
| Team agility facilitation | Leadership | [Unlock Your Team's Creativity](../../docs/career-development/training/undated-unlock-your-teams-creativity.md) | Strengthened through completed training | unknown |
| Customer opportunity discovery | Strategy and decision-making | [Unlock Your Team's Creativity](../../docs/career-development/training/undated-unlock-your-teams-creativity.md) | Strengthened through completed training | unknown |
| Creative climate development | Leadership | [Building Creative Organizations](../../docs/career-development/training/undated-building-creative-organizations.md) | Strengthened through completed training | unknown |
| Psychological safety | Leadership | [Building Creative Organizations](../../docs/career-development/training/undated-building-creative-organizations.md) | Strengthened through completed training | unknown |
| SBI feedback delivery | Communication and influence | [Building Creative Organizations](../../docs/career-development/training/undated-building-creative-organizations.md) | Strengthened through completed training | unknown |
| Organizational barrier analysis | Strategy and decision-making | [Building Creative Organizations](../../docs/career-development/training/undated-building-creative-organizations.md) | Strengthened through completed training | unknown |
| Gracious accountability | Leadership | [Building Creative Organizations](../../docs/career-development/training/undated-building-creative-organizations.md) | Strengthened through completed training | unknown |
| Breakdown-to-breakthrough facilitation | Facilitation | [Building Creative Organizations](../../docs/career-development/training/undated-building-creative-organizations.md) | Strengthened through completed training | unknown |
| High-volume ideation | Creativity and innovation | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/undated-creativity-generate-ideas-in-greater-quantity-and-quality.md) | Strengthened through completed training | unknown |
| Relevance and novelty balancing | Creativity and innovation | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/undated-creativity-generate-ideas-in-greater-quantity-and-quality.md) | Strengthened through completed training | unknown |
| Constraint-based creativity | Creativity and innovation | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/undated-creativity-generate-ideas-in-greater-quantity-and-quality.md) | Strengthened through completed training | unknown |
| Divergent thinking | Creativity and innovation | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/undated-creativity-generate-ideas-in-greater-quantity-and-quality.md) | Strengthened through completed training | unknown |
| Creative motivation | Leadership and self-management | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/undated-creativity-generate-ideas-in-greater-quantity-and-quality.md) | Strengthened through completed training | unknown |
| Creative burnout prevention | Leadership and self-management | [Creativity: Generate Ideas in Greater Quantity and Quality](../../docs/career-development/training/undated-creativity-generate-ideas-in-greater-quantity-and-quality.md) | Strengthened through completed training | unknown |
| Systematic inventive thinking | Creativity and innovation | [Thinking Creatively](../../docs/career-development/training/undated-thinking-creatively.md) | Strengthened through completed training | unknown |
| Creative problem-solving | Creativity and innovation | [Thinking Creatively](../../docs/career-development/training/undated-thinking-creatively.md) | Strengthened through completed training | unknown |
| Fixedness reduction | Creativity and innovation | [Thinking Creatively](../../docs/career-development/training/undated-thinking-creatively.md) | Strengthened through completed training | unknown |
| Ideation facilitation | Facilitation | [Thinking Creatively](../../docs/career-development/training/undated-thinking-creatively.md) | Strengthened through completed training | unknown |
| Idea evaluation | Strategy and decision-making | [Thinking Creatively](../../docs/career-development/training/undated-thinking-creatively.md) | Strengthened through completed training | unknown |
| Team creativity | Leadership | [Thinking Creatively](../../docs/career-development/training/undated-thinking-creatively.md) | Strengthened through completed training | unknown |
| Judgment calibration | Strategy and decision-making | [Improving Your Judgment for Better Decision-Making](../../docs/career-development/training/2025-01-08-improving-your-judgment-for-better-decision-making.md) | Strengthened through completed training | 2025-01-08 |
| Root-cause analysis | Strategy and decision-making | [Making Quick Decisions](../../docs/career-development/training/2025-01-08-making-quick-decisions.md) | Strengthened through completed training | 2025-01-08 |
| Urgency assessment | Strategy and decision-making | [Making Quick Decisions](../../docs/career-development/training/2025-01-08-making-quick-decisions.md) | Strengthened through completed training | 2025-01-08 |
| Collaborative decision-making | Leadership | [Making Quick Decisions](../../docs/career-development/training/2025-01-08-making-quick-decisions.md) | Strengthened through completed training | 2025-01-08 |
| Decision implementation | Leadership | [Making Quick Decisions](../../docs/career-development/training/2025-01-08-making-quick-decisions.md) | Strengthened through completed training | 2025-01-08 |
| Cognitive-bias identification | Critical thinking | [The Six Biases of Decision-Making](../../docs/career-development/training/undated-six-biases-of-decision-making.md) | Strengthened through completed training | unknown |
| Base-rate analysis | Strategy and decision-making | [The Six Biases of Decision-Making](../../docs/career-development/training/undated-six-biases-of-decision-making.md) | Strengthened through completed training | unknown |
| Confirmation-bias mitigation | Critical thinking | [The Six Biases of Decision-Making](../../docs/career-development/training/undated-six-biases-of-decision-making.md) | Strengthened through completed training | unknown |
| Availability-bias mitigation | Critical thinking | [The Six Biases of Decision-Making](../../docs/career-development/training/undated-six-biases-of-decision-making.md) | Strengthened through completed training | unknown |
| Probability calibration | Strategy and decision-making | [The Six Biases of Decision-Making](../../docs/career-development/training/undated-six-biases-of-decision-making.md) | Strengthened through completed training | unknown |
| Sunk-cost analysis | Strategy and decision-making | [The Six Biases of Decision-Making](../../docs/career-development/training/undated-six-biases-of-decision-making.md) | Strengthened through completed training | unknown |
| Structured decision-making | Strategy and decision-making | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| Problem framing | Strategy and decision-making | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| AI-assisted research | AI and automation | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| Bias management | Critical thinking | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| Premortem analysis | Strategy and decision-making | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| Stakeholder perspective analysis | Strategy and decision-making | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| Futurecasting | Strategy and decision-making | [Strengthen Your Decision-Making with Generative AI](../../docs/career-development/training/undated-strengthen-decision-making-with-generative-ai.md) | Strengthened through completed training | unknown |
| Rapport building | Communication and influence | [How to Be Both Assertive and Likable](../../docs/career-development/training/undated-how-to-be-both-assertive-and-likable.md) | Strengthened through completed training | unknown |
| Assertive negotiation | Communication and influence | [How to Be Both Assertive and Likable](../../docs/career-development/training/undated-how-to-be-both-assertive-and-likable.md) | Strengthened through completed training | unknown |
| Negotiation resilience | Leadership and self-management | [How to Be Both Assertive and Likable](../../docs/career-development/training/undated-how-to-be-both-assertive-and-likable.md) | Strengthened through completed training | unknown |
| Strategic information management | Strategy and decision-making | [How to Be Both Assertive and Likable](../../docs/career-development/training/undated-how-to-be-both-assertive-and-likable.md) | Strengthened through completed training | unknown |
| Negotiation posturing | Communication and influence | [How to Be Both Assertive and Likable](../../docs/career-development/training/undated-how-to-be-both-assertive-and-likable.md) | Strengthened through completed training | unknown |
| BATNA development | Strategy and decision-making | [How to Be Both Assertive and Likable](../../docs/career-development/training/undated-how-to-be-both-assertive-and-likable.md) | Strengthened through completed training | unknown |
| Adaptive negotiation | Communication and influence | [Negotiating with Agility](../../docs/career-development/training/undated-negotiating-with-agility.md) | Strengthened through completed training | unknown |
| Deep listening | Communication and influence | [Negotiating with Agility](../../docs/career-development/training/undated-negotiating-with-agility.md) | Strengthened through completed training | unknown |
| Negotiation improvisation | Communication and influence | [Negotiating with Agility](../../docs/career-development/training/undated-negotiating-with-agility.md) | Strengthened through completed training | unknown |
| Emotional preparation | Leadership and self-management | [Negotiating with Agility](../../docs/career-development/training/undated-negotiating-with-agility.md) | Strengthened through completed training | unknown |
| Value creation and capture | Strategy and decision-making | [Negotiating with Agility](../../docs/career-development/training/undated-negotiating-with-agility.md) | Strengthened through completed training | unknown |
| Negotiation self-assessment | Leadership and self-management | [Negotiating with Agility](../../docs/career-development/training/undated-negotiating-with-agility.md) | Strengthened through completed training | unknown |
| Negotiation research | Communication and influence | [Prepare for Negotiations](../../docs/career-development/training/undated-prepare-for-negotiations.md) | Strengthened through completed training | unknown |
| Negotiation rehearsal | Communication and influence | [Prepare for Negotiations](../../docs/career-development/training/undated-prepare-for-negotiations.md) | Strengthened through completed training | unknown |
| Post-negotiation review | Strategy and decision-making | [Prepare for Negotiations](../../docs/career-development/training/undated-prepare-for-negotiations.md) | Strengthened through completed training | unknown |
| Agenda preparation | Communication and influence | [Prepare for Negotiations](../../docs/career-development/training/undated-prepare-for-negotiations.md) | Strengthened through completed training | unknown |
| Counterpart analysis | Strategy and decision-making | [Prepare for Negotiations](../../docs/career-development/training/undated-prepare-for-negotiations.md) | Strengthened through completed training | unknown |
| Follow-up documentation | Documentation | [Prepare for Negotiations](../../docs/career-development/training/undated-prepare-for-negotiations.md) | Strengthened through completed training | unknown |
| Walk-away analysis | Communication and influence | [Negotiation Skills](../../docs/career-development/training/undated-negotiation-skills.md) | Strengthened through completed training | unknown |
| Tradeable identification | Communication and influence | [Negotiation Skills](../../docs/career-development/training/undated-negotiation-skills.md) | Strengthened through completed training | unknown |
| Salary negotiation | Career management | [Negotiation Skills](../../docs/career-development/training/undated-negotiation-skills.md) | Strengthened through completed training | unknown |
| Procurement negotiation | Commercial and vendor management | [Negotiation Skills](../../docs/career-development/training/undated-negotiation-skills.md) | Strengthened through completed training | unknown |
| Sales negotiation | Commercial and vendor management | [Negotiation Skills](../../docs/career-development/training/undated-negotiation-skills.md) | Strengthened through completed training | unknown |
| Conditional concession management | Communication and influence | [Negotiation Skills](../../docs/career-development/training/undated-negotiation-skills.md) | Strengthened through completed training | unknown |
| Strategic negotiation planning | Communication and influence | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| Stakeholder analysis | Strategy and decision-making | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| Deal structuring | Strategy and decision-making | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| BATNA analysis | Strategy and decision-making | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| Anchoring and counter-anchoring | Communication and influence | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| Concession sequencing | Communication and influence | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| Negotiation review | Strategy and decision-making | [Strategic Negotiation](../../docs/career-development/training/undated-strategic-negotiation.md) | Strengthened through completed training | unknown |
| Interest-based negotiation | Communication and influence | [Negotiation Foundations](../../docs/career-development/training/undated-negotiation-foundations.md) | Strengthened through completed training | unknown |
| Negotiation preparation | Communication and influence | [Negotiation Foundations](../../docs/career-development/training/undated-negotiation-foundations.md) | Strengthened through completed training | unknown |
| Tactical empathy | Communication and influence | [Negotiation Foundations](../../docs/career-development/training/undated-negotiation-foundations.md) | Strengthened through completed training | unknown |
| Collaborative problem-solving | Conflict resolution | [Negotiation Foundations](../../docs/career-development/training/undated-negotiation-foundations.md) | Strengthened through completed training | unknown |
| Conflict management | Conflict resolution | [Negotiation Foundations](../../docs/career-development/training/undated-negotiation-foundations.md) | Strengthened through completed training | unknown |
| Influence planning | Leadership | [Negotiation Foundations](../../docs/career-development/training/undated-negotiation-foundations.md) | Strengthened through completed training | unknown |
| AI workflow design | AI and automation | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Strengthened through applied project | 2026-07-13 |
| Custom GPT system instruction design | Prompt engineering | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Strengthened through applied project | 2026-07-13 |
| Human-in-the-loop automation | Workflow governance | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Demonstrated in project design | 2026-07-13 |
| FastAPI development | Software and APIs | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Practiced through wrapper implementation | 2026-07-13 |
| OpenAPI schema design | Software and APIs | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Practiced through GPT Action integration | 2026-07-13 |
| Private GitHub API integration | Version control and integration | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Demonstrated through authenticated wrapper access | 2026-07-13 |
| Secrets management | Security and governance | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Strengthened through credential separation | 2026-07-13 |
| Docker containerization | Deployment | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Practiced through wrapper implementation | 2026-07-13 |
| Render cloud deployment | Deployment | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Practiced and validated | 2026-07-13 |
| Technical QA and validation | Quality assurance | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | In progress through staged testing | 2026-07-13 |
| Technical documentation | Documentation | [Career Development GPT and Secure GitHub Automation](../../docs/career-development/applied-learning/2026-07-13-career-development-gpt-secure-github-automation.md) | Demonstrated through implementation and handoff records | 2026-07-13 |
| Human review of AI-generated business content | Quality assurance | [Nano Tips for Using ChatGPT for Business with Rachel Woods](../../docs/career-development/training/2025/2025-09-04-nano-tips-for-using-chatgpt-for-business.md) | Strengthened through completed training | 2025-09-04 |
| Generative AI use-case identification | AI and automation | [Nano Tips for Using ChatGPT for Business with Rachel Woods](../../docs/career-development/training/2025/2025-09-04-nano-tips-for-using-chatgpt-for-business.md) | Strengthened through completed training | 2025-09-04 |
| AI output ownership and licensing awareness | Security and governance | [Nano Tips for Using ChatGPT for Business with Rachel Woods](../../docs/career-development/training/2025/2025-09-04-nano-tips-for-using-chatgpt-for-business.md) | Strengthened through completed training | 2025-09-04 |

## Usage Rules

- Add a skill only when a lesson or applied-learning record meaningfully supports it.
- Link each entry to supporting evidence.
- Avoid duplicates that differ only by capitalization or wording.
- Do not represent suggested future skills as demonstrated skills.


============================================================

SOURCE FILE: templates/ai-use-case-intake-template.md

============================================================

# AI Use Case Intake Template

## Purpose

This template is used to evaluate whether a business problem is a good candidate for an AI-enabled solution.

It captures the business need, current workflow, user pain points, data/context requirements, platform fit, MCP/tool integration needs, governance considerations, and measurable success criteria.

Use this template before building prompts, agents, MCP tools, automations, dashboards, or AI product prototypes.

---

## 1. Use Case Summary

| Field | Details |
| --- | --- |
| Use Case Name |  |
| Business Area |  |
| Submitted By |  |
| Date Submitted |  |
| Primary User |  |
| Stakeholders |  |
| Status | New / Discovery / Prototype / Pilot / Approved / Deferred |

### One-Sentence Summary

Describe the AI opportunity in one sentence.

Example:

> An AI workflow that reviews menu, pricing, PLU, promotion, delivery markup, and deployment readiness data to identify risk before restaurant technology changes are released.

---

## 2. Business Problem

### What problem are we trying to solve?

Describe the issue, pain point, inefficiency, risk, or opportunity.

### Why does this problem matter?

Select all that apply:

- Time savings
- Cost reduction
- Error reduction
- Risk reduction
- Revenue growth
- Customer experience improvement
- Employee experience improvement
- Compliance readiness
- Operational consistency
- Decision quality improvement

### What happens if we do nothing?

Describe the cost of inaction.

---

## 3. Current-State Workflow

### How does the process work today?

| Step | Current Activity | Owner | Tool/System Used | Pain Point |
| --- | --- | --- | --- | --- |
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |

### Current workflow pain points

- 
- 
- 

---

## 4. Future-State AI-Assisted Workflow

### What should AI help with?

Select all that apply:

- Summarization
- Classification
- Risk detection
- Data comparison
- Research
- Drafting
- Recommendation generation
- Workflow routing
- Decision support
- Quality assurance
- Code generation
- Documentation generation
- Monitoring
- Reporting

### What should remain human-owned?

Examples:

- Final approval
- Customer communication
- Financial decision
- Compliance decision
- Production deployment
- Data correction
- Escalation
- Exception handling

### Future-state workflow

| Step | AI-Assisted Activity | Human Role | Expected Output |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |

---

## 5. Users and Stakeholders

### Primary User

Who will use the AI-enabled workflow?

### Secondary Users

Who else benefits from the output?

### Stakeholders

Examples:

- Product
- Engineering
- Operations
- Support
- Professional Services
- Finance
- Compliance
- Security
- Sales
- Customer Success
- Leadership

### User Skill Level

Select one:

- Business user
- Technical user
- Analyst
- Product manager
- Engineer
- Executive
- Mixed audience

---

## 6. Data and Context Requirements

### What information does the AI need?

Examples:

- Documents
- Spreadsheets
- CSV files
- PDFs
- Internal knowledge base
- Public APIs
- Private APIs
- System logs
- Support tickets
- Product data
- Pricing data
- Customer data
- Market data
- Regulatory data
- Financial data

### Data source inventory

| Data Source | Owner | Format | Internal/Public | Sensitivity | Required? |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

### Data sensitivity

Select all that apply:

- Public
- Internal
- Confidential
- Customer-specific
- Financial
- Personal data
- Regulated data
- Security-sensitive
- Unknown

### Data quality concerns

- Incomplete data
- Duplicate records
- Conflicting values
- Outdated information
- Missing identifiers
- Manual entry errors
- Unstructured text
- Unknown source reliability

---

## 7. AI Platform Fit

### Candidate AI platform or tool

Select possible options:

- ChatGPT
- Claude
- GitHub Copilot
- Codex-style development agent
- Claude Code-style project agent
- Custom GPT
- MCP-enabled AI client
- Enterprise copilot
- Internal automation platform
- Custom application
- Unsure

### Platform selection criteria

| Criteria | Notes |
| --- | --- |
| Needs file analysis |  |
| Needs code generation |  |
| Needs API/tool access |  |
| Needs private enterprise data |  |
| Needs repeatable workflow |  |
| Needs human approval |  |
| Needs audit trail |  |
| Needs UI/dashboard |  |
| Needs automation |  |
| Needs integration with existing systems |  |

### Initial platform recommendation

Recommendation:

Rationale:

---

## 8. MCP / Tool Integration Need

### Does this use case need MCP, APIs, or external tools?

Select one:

- No, prompt-only workflow is enough
- Maybe, needs further review
- Yes, needs file access
- Yes, needs public API access
- Yes, needs private API access
- Yes, needs database/system access
- Yes, needs workflow/action execution

### Candidate tool actions

Examples:

- Search documents
- Compare spreadsheets
- Query public API
- Summarize company data
- Analyze pricing risk
- Check vendor vulnerabilities
- Monitor regulatory changes
- Create a report
- Update a ticket
- Send notification
- Create draft communication

### Proposed MCP-style tool names

Examples:

- `restaurant.analyze_menu_risk`
- `finance.summarize_public_company`
- `regulatory.monitor_rule_changes`
- `security.check_vendor_vulnerabilities`

---

## 9. UI and Workflow Experience

### What type of user experience is needed?

Select all that apply:

- Chat interface
- Intake form
- Dashboard
- Report generator
- Review queue
- Approval workflow
- Alert/notification
- Workflow status tracker
- Embedded assistant
- Prototype only
- No UI needed yet

### What should the AI output look like?

Examples:

- Executive summary
- Risk report
- Checklist
- Table
- Scorecard
- Recommendation memo
- Comparison report
- Draft email
- Ticket summary
- Markdown document
- JSON output
- Dashboard data

### Human review flow

| Review Area | Details |
| --- | --- |
| Reviewer |  |
| Review Step |  |
| Approval Required? | Yes / No |
| Escalation Path |  |

---

## 10. Governance and Risk Review

### Primary risk areas

Select all that apply:

- Incorrect output
- Hallucinated information
- Incomplete context
- Data leakage
- Unauthorized access
- Poor source quality
- Compliance risk
- Customer impact
- Financial impact
- Security risk
- Operational disruption
- Over-automation
- Lack of auditability

### Risk level

Select one:

- Low
- Medium
- High
- Critical
- Unknown

### Required controls

Select all that apply:

- Human approval
- Source citations
- Output confidence notes
- Access control
- Audit log
- Data masking
- Restricted actions
- Manual fallback process
- Testing before rollout
- Legal/compliance review
- Security review

### Go / No-Go Notes

Recommendation:

Reasoning:

---

## 11. Success Metrics

### What does success look like?

| Metric | Baseline | Target | Measurement Method |
| --- | --- | --- | --- |
| Time saved |  |  |  |
| Error reduction |  |  |  |
| Cycle time reduction |  |  |  |
| Adoption rate |  |  |  |
| User satisfaction |  |  |  |
| Risk reduction |  |  |  |
| Cost avoidance |  |  |  |

### Qualitative success indicators

- Users trust the output
- Review quality improves
- Fewer escalations occur
- Stakeholders have better visibility
- Work becomes easier to repeat
- The solution can be reused by other teams

---

## 12. Pilot / MVP Recommendation

### Should this move forward?

Select one:

- Yes, proceed to prototype
- Yes, proceed to pilot
- Needs more discovery
- Not a good AI use case
- Better suited for automation without AI
- Better suited for process improvement first
- Defer

### Recommended MVP scope

Describe the smallest useful version.

### Pilot users

Who should test it?

### Pilot success criteria

1. 
2. 
3. 

---

## 13. Final Recommendation

### Summary

Briefly summarize the use case, value, and recommendation.

### Recommended next action

Select one:

- Build prompt workflow
- Build reusable template
- Build custom GPT/assistant
- Build MCP tool
- Build API-backed workflow
- Build dashboard/prototype
- Conduct data review
- Conduct governance review
- Run pilot
- Do not proceed

### Decision owner

Name / role / team

### Notes

Additional context, assumptions, or open questions.

---

## Enterprise AI Architecture Value

This intake process supports Enterprise AI Product Solution Architecture by creating a repeatable way to move from business problem identification to AI use case evaluation, platform selection, context planning, MCP/tool design, governance review, and measurable business value.


============================================================

SOURCE FILE: templates/mcp-tool-contract-template.md

============================================================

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


============================================================

SOURCE FILE: tools/career-log-wrapper/app/models.py

============================================================

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class FileChange(BaseModel):
    model_config = ConfigDict(extra="forbid")

    path: str = Field(min_length=4, max_length=500)
    operation: Literal["create", "update"]
    content: str = Field(min_length=1)


class WritePackage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    commit_message: str = Field(min_length=5, max_length=120)
    files: list[FileChange] = Field(min_length=1)


class PublishRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    approval_token: str = Field(min_length=20)
    package: WritePackage
