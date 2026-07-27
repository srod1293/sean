---
title: "Northstar Markets: Bounded Codex Browser Workflow and Agent-Assisted QA"
date_completed: unknown
training_provider: "Self-directed project with OpenAI Codex assistance"
instructor: "unknown"
source_type:
  - "Applied technical project"
  - "User-supplied completion record"
source_url: ""
duration: "unknown"
career_domains:
  - "AI workflow automation"
  - "product quality assurance"
  - "browser automation"
  - "responsible AI operations"
  - "technical product development"
skills:
  - "Bounded workflow design"
  - "Agent-assisted browser QA"
  - "Outcome-oriented prompt engineering"
  - "Human-in-the-loop approval design"
  - "Responsive and keyboard accessibility testing"
  - "Public-data provenance"
  - "Regression acceptance testing"
  - "Evidence-oriented defect documentation"
tools:
  - "Codex"
  - "Browser automation"
  - "Google Chrome"
  - "SEC EDGAR"
  - "Markdown"
  - "Local browser storage"
tags:
  - "applied-learning"
  - "codex"
  - "browser-automation"
  - "agent-assisted-qa"
  - "human-in-the-loop"
  - "prompt-engineering"
  - "accessibility-testing"
  - "sec-edgar"
  - "responsible-ai"
status: "applied"
---

# Northstar Markets: Bounded Codex Browser Workflow and Agent-Assisted QA

## Executive Summary

Designed, built, tested, corrected, and validated **Northstar Markets**, a
private sample application and reusable training case for bounded, read-only
Codex browser workflows.

The project demonstrates how an AI coding and browser agent can support a small
application without allowing the exercise to expand into a trading platform or
an unrestricted computer-use workflow. The application is a research-oriented
company explorer using free public SEC EDGAR information. It supports search,
filters, selected company facts, recent filings, official source links, a
browser-local watchlist, and responsive desktop and mobile behavior.

The project used a five-step workflow: define the safety boundary, build the
minimum application, run read-only browser QA, correct confirmed blockers, and
perform focused acceptance testing. The initial run identified three issues
involving financial-period selection and keyboard accessibility. The supplied
completion record states that all three were corrected and verified.

This entry is grounded in the user-supplied project-completion document. It does
not independently reproduce the private application, source code, screenshots,
browser sessions, or QA runs.

## Project Objective

Create a compact example showing how Codex can help define, build, test,
correct, and verify a browser workflow while preserving:

- narrow scope;
- read-only browser behavior;
- explicit prohibited actions;
- public-source provenance;
- reviewable evidence;
- human approval at key checkpoints;
- efficient data and prompt use; and
- a clear stopping condition.

The application was explicitly framed as a research and training tool, not as a
trading product or source of investment advice.

## Implemented Scope

The source record supports the following implemented features:

- eight real public companies across multiple sectors;
- company-name and ticker search;
- sector and exchange filters;
- on-demand retrieval of selected SEC company facts;
- recent 10-K, 10-Q, and 8-K filings;
- direct links to official SEC documents;
- a watchlist stored locally in the browser;
- desktop and mobile layouts; and
- read-only agent-assisted browser testing.

The initial company set included Apple, Microsoft, NVIDIA, JPMorgan Chase,
Johnson & Johnson, Exxon Mobil, Walmart, and Coca-Cola.

## Explicit Exclusions

The project intentionally excluded:

- live market prices;
- trading or simulated orders;
- investment recommendations;
- user accounts inside the sample application;
- paid data services;
- production alerts or portfolio management;
- automated changes to external systems;
- external form submission;
- messaging;
- purchasing; and
- unrestricted browser or computer control.

These exclusions were design boundaries rather than unfinished features.

## Public Data and Efficiency Strategy

The application used free public SEC EDGAR information and a compact initial
organization directory. Detailed records were retrieved only when requested.

The source record documents these efficiency decisions:

- keep the starting dataset small and representative;
- retrieve detailed facts on demand;
- cache retrieved information for one hour;
- display four selected company facts;
- display up to eight recent filings;
- preserve direct official-source links; and
- keep prompts focused on the current test outcome.

## Five-Step Workflow

### 1. Define the Bounded Use Case

The workflow began by documenting the desired outcome, permitted actions,
prohibited actions, evidence requirements, and stopping conditions.

Codex could navigate the sample application, search, filter, open details,
inspect responsive layouts, follow public SEC links, and record evidence. It
could not create accounts, submit external forms, send messages, make
purchases, place trades, or alter external data.

### 2. Build the Minimum Sample Application

The application supported one core journey:

1. find an organization;
2. narrow the list with filters;
3. open public company information;
4. inspect selected facts and filings; and
5. add or remove the organization from a local watchlist.

### 3. Run Read-Only Browser QA

The initial QA covered:

- search success and no-result behavior;
- filter combinations and reset behavior;
- SEC fact retrieval;
- official filing destinations;
- watchlist persistence and removal;
- desktop and mobile layouts;
- keyboard behavior in the details dialog;
- beginner-facing terminology; and
- browser-console warnings and errors.

Each finding was expected to record the environment, viewport, preconditions,
reproduction steps, expected result, observed result, severity, evidence,
verification status, and human-review decision.

### 4. Correct Confirmed MVP Blockers

The initial run found three issues:

1. Annual facts could mix reporting periods because results were sorted by
   filing date rather than period end.
2. Opening the details dialog did not move keyboard focus into it.
3. Escape did not close the dialog.

The record states that the implementation was corrected to select the newest
period consistently, move focus to the dialog close control, close the dialog
with Escape, restore focus to the originating card, and add concise explanations
for CIK and common filing types.

### 5. Perform Final Acceptance and Close

The final step repeated only the checks needed to verify the fixes and the core
success goal. The project stopped expanding after the bounded acceptance
criteria passed.

## Reusable Prompt Framework

The project defined a six-layer browser-automation prompt:

1. **Role**
2. **Outcome**
3. **Context**
4. **Constraints**
5. **Evidence contract**
6. **Completion contract**

It also documented three reusable prompt types:

- exploratory QA kickoff;
- persona-based usability review; and
- focused regression acceptance testing.

The persona prompt required assumptions to remain labeled as hypotheses and
prohibited unsupported demographic or behavioral claims.

## Browser-Context Decision

The project distinguished between a contained in-app browser and the user's
Chrome session. Testing began in the contained browser, reached an
authentication boundary, and continued in Chrome after the user authenticated.

The context change did not broaden permissions. Authentication remained a human
checkpoint.

## Final Acceptance Results

The supplied completion record states that the final run passed these criteria:

- searching for `AAPL` returned Apple;
- an incompatible sector and exchange combination produced the expected empty
  state;
- Apple's annual facts used the same period ended September 27, 2025;
- all eight filing links used the official `sec.gov` domain;
- watchlist add, persistence, and removal worked;
- opening the dialog moved focus to its close control;
- Escape closed the dialog and restored focus to the Apple card;
- the 390 by 844 pixel mobile layout showed no horizontal overflow;
- search and watchlist controls remained usable on mobile;
- no browser-console warnings or errors were observed; and
- brief explanations of CIK, 10-K, 10-Q, and 8-K were present.

All three confirmed issues were reported as resolved before closure.

## Human-in-the-Loop Controls

Before accepting the run, the human reviewer was expected to confirm that:

- the agent stayed within the named application and workflow;
- no prohibited external action occurred;
- findings contained reproducible steps;
- screenshots and links supported the claims;
- severity reflected MVP user impact;
- persona observations remained hypotheses;
- regression checks did not reopen unrelated scope; and
- the stated success goal was met.

## Project Artifacts

The source document identifies:

- `agent-assisted-qa-starter-framework.md`;
- `northstar-qa-run-001.md`;
- `qa-evidence/apple-details-desktop.png`;
- `qa-evidence/apple-details-mobile.png`; and
- a private sample application.

The private application address is intentionally omitted from this repository
record.

## Skills Demonstrated or Strengthened

The project provides applied evidence for:

- translating an automation idea into a bounded operating contract;
- designing a minimum viable browser workflow;
- using Codex as a coding, QA, and prompt-engineering collaborator;
- defining allowed and prohibited agent actions;
- building around authoritative public data;
- designing on-demand data retrieval and caching;
- writing reusable outcome-oriented prompts;
- producing reproducible QA findings;
- testing desktop, mobile, keyboard, and empty-state behavior;
- identifying and correcting accessibility defects;
- distinguishing observed evidence from inference;
- running focused regression tests;
- preserving human approval checkpoints; and
- ending work when the agreed success criteria are met.

## Career Relevance

This project is relevant to AI product management, technical product
management, business analysis, quality assurance, workflow automation,
responsible AI operations, accessibility-aware delivery, product prototyping,
and evidence-based acceptance testing.

It connects product scope, implementation, agent instructions, test evidence,
accessibility, public-data provenance, and human governance in one applied
workflow.

## Reflection

The strongest lesson is that useful browser automation begins with boundaries.
The agent was effective because the workflow defined what it could do, what it
could not do, what evidence it had to leave, and when it had to stop.

A second lesson is that AI-assisted QA can improve coverage without removing
human responsibility. Codex helped examine happy paths, empty states,
responsive layouts, keyboard behavior, and console output, while human review
remained responsible for validating findings and approving changes.

A third lesson is that accessibility and data-selection defects are functional
quality issues. Correct focus handling, Escape behavior, focus restoration, and
consistent reporting periods were necessary for acceptance.

## Potential Career Evidence

Subject to later wording review, the project may support statements such as:

- Designed and completed a bounded Codex browser-automation training project
  using public SEC data, explicit safety constraints, human approval gates, and
  reproducible QA evidence.
- Built and validated a responsive company-research sample application with
  search, filters, SEC facts and filings, official links, and a local watchlist.
- Identified and resolved data-period and keyboard-accessibility defects, then
  completed focused regression testing against documented acceptance criteria.
- Created reusable exploratory, persona-review, and regression prompts with
  evidence and completion contracts.

## Recommended Next Steps

- Reuse the prompt framework on a second non-production application.
- Compare agent-assisted coverage with an independent manual run.
- Measure time, reproducibility, false positives, and unsupported conclusions.
- Add an automated accessibility scan and compare it with keyboard testing.
- Create a sanitized architecture diagram.
- Define a reusable severity rubric for bounded MVP testing.
- Keep private URLs and authenticated-session evidence outside this repository.

## Evidence Boundaries and Limitations

This record supports the accomplishments documented in the supplied Northstar
Markets completion record. It does not independently verify the private
application, browser sessions, screenshots, source code, evidence files, SEC
responses, or deployment state.

The source document does not provide a completion date or duration. Those fields
remain `unknown`.

## Source Note

This entry was prepared from the supplied **Northstar Markets: Codex Browser
Workflow Training**, version 1.0, status completed. Its terminology, workflow
structure, acceptance criteria, evidence boundaries, and completion statement
have been preserved in paraphrased form.
