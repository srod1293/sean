---
title: Career Development GPT and Secure GitHub Automation
date_completed:
training_provider: Self-directed project with OpenAI ChatGPT assistance
instructor: unknown
source_type: Applied technical project
source_url:
duration: unknown
career_domains:
  - AI product development
  - workflow automation
  - career development systems
  - secure API integration
  - technical documentation
skills:
  - prompt engineering
  - system instruction design
  - API integration
  - OpenAPI schema design
  - FastAPI development
  - GitHub automation
  - containerization
  - cloud deployment
  - PowerShell troubleshooting
  - secrets management
  - QA and validation
  - technical documentation
tools:
  - ChatGPT Custom GPTs
  - OpenAI GPT Actions
  - GitHub
  - GitHub REST API
  - FastAPI
  - Uvicorn
  - OpenAPI
  - Docker
  - Render
  - PowerShell
  - VS Code
tags:
  - applied-learning
  - custom-gpt
  - career-development
  - github-automation
  - secure-automation
  - applied-ai
status: applied
---

# Career Development GPT and Secure GitHub Automation

## Executive Summary

Designed and implemented the working foundation of a private Career Development Log Custom GPT that converts supported learning sources into structured career-development Markdown records.

The solution connects a Custom GPT to the private GitHub repository `seanrpar/sean` on branch `main` through a restricted FastAPI wrapper deployed on Render. The wrapper provides controlled repository-reading operations and a two-stage prepare/publish process designed to prevent unreviewed or unauthorized writes.

This record is classified primarily as an applied-learning project because it documents the practical design, implementation, deployment, testing, and governance of a functioning technical workflow. It is not a record of a fully completed production rollout. Final Custom GPT Action QA and publication of the first explicitly approved lesson remain in progress.

## Project Objective

Create a private, reusable system that can:

1. process training transcripts, documents, notes, screenshots, and other supported sources;
2. preserve distinctions between source facts, interpretation, and suggested career application;
3. convert learning into standardized Markdown records;
4. identify sensitive information and possible duplicate records;
5. inspect a private GitHub career-development repository;
6. prepare an exact proposed file package without publishing it;
7. require explicit user approval before any GitHub write; and
8. verify the resulting files and commit after publication.

## Source-Supported Accomplishments

The following accomplishments are directly supported by the project evidence:

- Defined the Custom GPT's role, workflow, source-fidelity requirements, metadata standards, Markdown structures, duplicate-handling rules, sensitive-information controls, and GitHub approval gate.
- Compared multiple instruction approaches and selected the production-oriented “Version A” instruction set.
- Created the career-development folder structure and reusable templates in the private GitHub repository `seanrpar/sean` on branch `main`.
- Added and pushed 11 initial Markdown files covering:
  - the career-development log;
  - the skills index;
  - the goals and development plan;
  - record folders; and
  - reusable templates.
- Built a restricted FastAPI wrapper providing GitHub read operations and a two-stage prepare/publish workflow.
- Added environment-based configuration, security validation, automated tests, API documentation, and Docker deployment support.
- Committed 15 wrapper files containing 756 insertions in commit `a07e596`.
- Deployed the wrapper service on Render.
- Verified the public health endpoint.
- Verified authenticated access from the wrapper to the private GitHub repository.
- Confirmed that the deployed wrapper was restricted to:
  - owner: `seanrpar`;
  - repository: `sean`;
  - branch: `main`;
  - visibility: `private`;
  - allowed path: `docs/career-development/`; and
  - allowed path: `templates/career-development/`.
- Validated repository-status retrieval.
- Validated career-development file listing.
- Validated individual Markdown file reading.
- Validated preparation of a proposed file package without publication.
- Created and saved the Career Development Log Custom GPT privately with the visibility setting **Only me**.

## Confirmed Technologies and Tools

### AI and Workflow Design

- ChatGPT Custom GPTs
- OpenAI GPT Actions
- system instruction design
- human-in-the-loop approval workflows

### API and Integration

- FastAPI
- Uvicorn
- OpenAPI
- GitHub REST API
- authenticated private-repository access

### Deployment and Development

- Docker
- Render
- PowerShell
- VS Code
- environment-variable configuration

### Repository and Documentation

- GitHub
- Markdown
- structured YAML metadata
- version-controlled career-development documentation

## Technical Architecture

```text
Supported learning source
  -> Career Development Log Custom GPT
  -> OpenAPI Custom GPT Action
  -> Restricted FastAPI wrapper on Render
  -> GitHub REST API
  -> private repository seanrpar/sean
  -> branch main
```

## Security and Governance Controls

The project evidence confirms the following controls:

- `GITHUB_TOKEN`, `WRAPPER_API_KEY`, and `APPROVAL_SIGNING_SECRET` are handled as separate secret values.
- The GitHub credential remains on the server rather than being placed in Custom GPT instructions.
- The repository owner, repository name, and branch are fixed by the wrapper.
- GitHub access is restricted to approved career-development path prefixes.
- Proposed file packages are validated before publication.
- Preparing a package does not write it to GitHub.
- Publication requires a separate, explicit approval step.
- A changed package requires a new preparation and approval cycle.
- A stale repository state causes the prepared package to be rejected.
- Sensitive information must be identified and sanitized before repository storage.
- Duplicate checks consider title, completion date, provider, source URL, filename similarity, and overlapping content.
- Original transcripts are not stored unless specifically requested.
- Deletes and force pushes are outside the intended workflow.

## Source-Supported Testing and Validation

### Confirmed Tests

- Public wrapper health-endpoint test
- Authenticated private-repository access test
- Fixed repository and branch configuration check
- Allowed-path configuration check
- Repository-status operation
- Career-development file-listing operation
- Individual Markdown file-reading operation
- Prepare-without-publish operation
- Local and deployed wrapper behavior checks
- Private Custom GPT creation and visibility check

### Validation Still in Progress

The following work remains open and must not be represented as complete:

- complete read-only Custom GPT Action testing from inside the GPT;
- process a real learning source through the Custom GPT;
- confirm that ambiguous language does not trigger publication;
- confirm that explicit approval can trigger the intended publication operation;
- publish the first explicitly approved lesson;
- independently inspect the resulting files and GitHub commit;
- confirm complete end-to-end Action behavior; and
- review whether completion metadata should be updated after full validation.

## Current Project Status

The learning documented in this record has been applied in a real technical project.

The following components are in place:

- private GitHub repository structure;
- career-development indexes and templates;
- restricted FastAPI wrapper;
- GitHub authentication;
- path and branch restrictions;
- two-stage prepare/publish controls;
- Docker deployment configuration;
- Render deployment;
- private Custom GPT shell; and
- several successful read and dry-run tests.

The project remains in active validation. It should not be described as fully complete or fully production-validated until final Custom GPT Action QA and the first approved lesson publication have been completed and independently verified.

## Skills Learned or Strengthened

The evidence supports the following skills as learned, practiced, or strengthened through the project:

- translating a business need into a structured AI-assisted workflow;
- writing detailed production-oriented Custom GPT instructions;
- designing human-in-the-loop automation;
- implementing REST API operations with FastAPI and Uvicorn;
- defining OpenAPI operations for Custom GPT Actions;
- integrating an API service with a private GitHub repository;
- designing two-stage prepare-and-publish controls;
- separating application secrets and environment configuration;
- applying repository, branch, and path allowlists;
- containerizing an API service with Docker;
- deploying and validating a service on Render;
- troubleshooting PowerShell commands, local ports, processes, authentication, and deployment settings;
- designing QA checkpoints for read, prepare, approval, publish, and verification stages; and
- maintaining detailed technical implementation and handoff documentation.

## Interpretation

The following statements are interpretations derived from the confirmed project evidence and require user review:

- The project demonstrates the ability to combine AI workflow design, API integration, cloud deployment, version control, and governance controls into a practical internal tool.
- The implementation suggests an understanding that prompt instructions alone are insufficient for high-consequence repository operations and that important controls should also be enforced in application code.
- The troubleshooting record suggests persistence in resolving authentication, process, port, local-environment, and cloud-deployment issues.
- The combination of documentation standards, approval gates, and technical restrictions suggests strength in converting business and governance requirements into executable system behavior.
- The project may provide stronger career evidence than a standalone training course because it includes implemented artifacts, a named commit, deployment, testing, and unresolved QA items that can be tracked to closure.

These interpretations should not be treated as confirmed self-assessments until approved.

## Suggested Career Application

All content in this section is suggested and requires confirmation.

### Potential Role Relevance

This project may be relevant to responsibilities associated with:

- AI Product Manager;
- Technical Product Manager;
- Senior Business Systems Analyst;
- Solutions Architect;
- Technical Program Manager;
- AI workflow or platform lead;
- automation strategist; and
- business process or workflow architect.

The project alone does not establish qualification for any of these roles.

### Suggested Resume Bullets

- Designed and deployed the foundation of a private Career Development Log Custom GPT integrating OpenAI GPT Actions, FastAPI, Docker, Render, and GitHub to convert learning sources into structured, version-controlled Markdown records.

- Implemented a human-in-the-loop GitHub publishing workflow using fixed repository controls, path allowlists, separated credentials, prepare/publish validation, sensitive-data review, and explicit approval before writes to `main`.

- Built and tested a restricted FastAPI wrapper for private GitHub operations, including repository inspection, Markdown file retrieval, and no-write package preparation; committed 15 files with 756 insertions in commit `a07e596`.

- Established a reusable career-evidence framework connecting applied learning to demonstrated skills, development goals, interview evidence, portfolio opportunities, and performance-review documentation.

These bullets should remain suggestions until scope, authorship, wording, and target-role relevance are confirmed.

### Suggested STAR Interview Framework

**Situation — suggested framing:**  
Professional learning from transcripts, videos, notes, and documents did not have a consistent process for becoming reusable, source-grounded career evidence.

**Task — suggested framing:**  
Design a private AI-assisted workflow that could structure learning, protect sensitive information, preserve human approval, and store approved records in a private GitHub repository.

**Action — source-supported foundation:**  
Defined the GPT workflow and documentation standards; built a restricted FastAPI wrapper; separated authentication and signing secrets; fixed repository, branch, and allowed paths; created a two-stage prepare/publish process; containerized and deployed the service; and tested repository access and non-publishing preparation behavior.

**Result — suggested wording requiring confirmation:**  
Established the working technical foundation for repeatable career-development documentation while retaining human approval and repository safeguards. Final end-to-end lesson publication validation remains in progress.

### Suggested Portfolio Opportunities

- A sanitized architecture diagram of the GPT-to-wrapper-to-GitHub workflow
- A case study explaining the business problem, design choices, risks, controls, tests, and remaining work
- A generalized OpenAPI schema showing the read, prepare, and publish operation pattern
- A sanitized demonstration of source material being converted into a structured applied-learning record
- A decision record explaining why a restricted wrapper was used instead of direct GitHub access
- A QA matrix covering Action authentication, reads, ambiguous approval, explicit approval, stale packages, path restrictions, and post-write verification

Do not publish wrapper code, schemas, endpoints, screenshots, or configuration details without a separate security and ownership review.

### Suggested Performance-Review Evidence

Potential evidence categories include:

- applied AI and workflow-automation capability;
- secure process and governance design;
- implementation ownership;
- technical troubleshooting;
- cloud deployment;
- process standardization;
- documentation quality; and
- integration across AI, APIs, GitHub, and career-development processes.

These are suggested evidence categories, not confirmed performance-review statements.

## Suggested Development Goals

The following goals are proposals and require confirmation:

1. Complete end-to-end Custom GPT Action QA, including read, prepare, ambiguous-approval, explicit-approval, publish, and independent verification tests.
2. Publish and verify the first approved career-development lesson through the controlled workflow.
3. Create a reusable QA checklist for future Custom GPT Action changes.
4. Produce a sanitized architecture and implementation case study suitable for private portfolio use.
5. Strengthen formal API testing and deployment-monitoring practices.
6. Define measurable criteria for full end-to-end validation and project completion.

## Suggested Reflections

- Which project component best demonstrates applied technical growth: workflow design, API development, security controls, deployment, or troubleshooting?
- Which portions were personally implemented, adapted with AI assistance, or validated through testing?
- What technical decisions would be changed in a second version?
- What evidence is still needed before describing the workflow as production-ready?
- Which target role should guide the final resume and portfolio language?
- Should the Render service and wrapper remain a private operational tool, become a sanitized portfolio case study, or both?

These prompts are not statements of the user's confirmed experience or opinion.

## Questions and Knowledge Gaps

- The project does not have a confirmed completion date.
- The duration is unknown.
- Final Custom GPT Action read-only tests have not been fully confirmed.
- Ambiguous-versus-explicit approval behavior has not been fully validated end to end.
- The first approved lesson has not yet been published through the workflow.
- The resulting publication commit has not been independently verified.
- Resume wording, role relevance, portfolio scope, and personal reflections have not been confirmed.
- Final completion remains open pending the outstanding QA and publication checks.

## Recommended Next Steps

1. Complete the remaining read-only Action tests inside the private Custom GPT.
2. Use a real but non-sensitive learning source for the first end-to-end record.
3. Confirm that ambiguous approval language produces no write.
4. Review the complete proposed lesson and index package.
5. Prepare the exact package without publication.
6. Provide explicit GitHub-write approval in a separate step.
7. Publish the approved package.
8. Independently verify the new files and commit.
9. Update this record with the final test results and confirmed completion metadata.

## Source Notes and Limitations

This draft is based on the supplied project-evidence record covering implementation work, command outputs, screenshots, repository commits, wrapper API tests, and deployment confirmations from July 13, 2026.

The evidence document is treated as the authoritative source for this draft. The original implementation conversation is not included and is not proposed for storage.

Commit `a07e596`, the repository name `seanrpar/sean`, the branch `main`, the documented technologies, the initial repository-file counts, and the listed test results are preserved as source-supported facts.

The final end-to-end Custom GPT Action publication test had not been completed when the evidence record was prepared. This record must therefore not be used to claim that the project is fully complete, fully production-ready, or fully validated.

All resume bullets, role associations, STAR framing, reflections, portfolio ideas, performance-review uses, and proposed development goals are suggestions pending user confirmation.
