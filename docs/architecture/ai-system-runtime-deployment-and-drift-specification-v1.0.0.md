---
title: AI System Runtime, Deployment, and Drift Specification
id:
object_type: standard
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/architecture/ai-system-runtime-deployment-and-drift-specification-v1.0.0.md
relationships:
  references:
    - ARC-MET-001
    - ARC-ADP-001
---

# AI System Runtime, Deployment, and Drift Specification

## 1. Purpose

This specification defines the minimum repository architecture for representing how a canonical AI System relates to runtime capabilities, deployment targets, production state, verification evidence, synchronization, and drift.

It does not deploy any system, create production configuration, grant write authority, or replace the Platform Adapter Model.

## 2. Scope

This specification applies to repository-managed AI System Specifications and any future deployment records or adapter records that describe their implementation outside the repository.

It is architecture before automation. It defines concepts, states, and boundaries so later work can validate or automate operationalization without conflating repository truth with deployed reality.

## 3. Authority

`docs/architecture/03-metadata-standard.md` remains the metadata authority.

`docs/architecture/07-platform-adapter-model.md` remains the broader adapter authority for transforming, packaging, synchronizing, or delivering canonical repository content to external platforms.

This specification narrows the operationalization model for AI Systems:

- canonical repository state;
- runtime capability;
- deployment configuration;
- production state;
- observed deployment state;
- version alignment;
- synchronization;
- drift.

If this specification conflicts with the Metadata Standard or Platform Adapter Model, the more general architecture authority controls until a governed revision resolves the conflict.

## 4. Core Distinctions

Priority 4C preserves five distinct concepts.

| Concept | Meaning |
|---|---|
| Canonical repository state | The governed AI System Specification and related repository artifacts at a known repository revision. |
| Runtime capability | A capability available in an execution environment, such as file access, browsing, API access, MCP tools, spreadsheet editing, image input, or connector use. |
| Deployment configuration | Platform-specific settings, uploaded instructions, knowledge files, actions, connectors, permissions, secrets, visibility, and environment settings used to implement an AI System. |
| Production state | Whether a deployment is approved for routine intended use. |
| Observed deployment state | What has actually been verified about a deployment at a point in time. |

These concepts must not be collapsed into one lifecycle value.

## 5. Concept Model Decisions

| Concept | Priority 4C Decision |
|---|---|
| Canonical System Version | REQUIRED |
| Runtime Capability Requirements | OPTIONAL |
| Runtime Capability Availability | OPTIONAL |
| Deployment Target | REQUIRED when a deployment is represented |
| Deployment Configuration | CONDITIONAL |
| Deployed Version | REQUIRED when a deployment is represented |
| Deployment Verification State | REQUIRED when a deployment is represented |
| Drift State | REQUIRED when a deployment is represented |
| Last Verified Timestamp | REQUIRED when verification has occurred |
| Deployment Provenance | REQUIRED when a deployment is represented |

## 6. Canonical Repository State

The canonical repository state is identified by:

- AI System Specification canonical path;
- AI System Specification version;
- repository commit or merge SHA;
- applicable Knowledge and Behavioral artifacts where composition is documented;
- applicable architecture authority versions.

The canonical repository state does not prove that a runtime or deployment has been updated.

## 7. Runtime Capability Model

AI System specifications may describe runtime-sensitive behavior in prose. Priority 4C recognizes four categories:

| Category | Meaning |
|---|---|
| `core-system-behavior` | Behavior required by the canonical AI System regardless of runtime. |
| `optional-runtime-capability` | Behavior available only when a runtime provides the needed tool, connector, file access, or modality. |
| `platform-specific-deployment-configuration` | Settings or implementation details required by a specific target platform. |
| `unsupported-or-not-evidenced` | Behavior not supported by the source evidence or not verified in the runtime. |

These categories are conceptual architecture terms, not new universal lifecycle states or object types.

## 8. Runtime Capability Availability

Runtime capability availability is observed at execution time or during deployment verification. It may differ across:

- ChatGPT Custom GPTs;
- ChatGPT Projects;
- ChatGPT Skills;
- MCP-enabled agents;
- API applications;
- local Codex workflows;
- Microsoft Copilot or Copilot Studio agents;
- other approved target environments.

Availability must not be inferred from repository content alone.

## 9. Deployment Target Model

A deployment target is a concrete environment where a canonical AI System may be implemented.

Priority 4C recognizes target families already evidenced in the repository:

- Custom GPT;
- ChatGPT Project or Skill;
- API or wrapper application;
- MCP-enabled agent;
- local/Codex workflow;
- Microsoft 365 Copilot or Copilot Studio agent;
- other platform-adapter-supported destination.

The target family may be described in prose until a deployment record is justified.

## 10. Deployment Record Decision

Priority 4C chooses:

LIGHTWEIGHT DEPLOYMENT RECORD REQUIRED WHEN A DEPLOYMENT IS CLAIMED

No deployment records are created in Priority 4C.

A future deployment record may use existing object type `reference` unless a later architecture decision proves a new object type is required.

Do not create deployment records merely because an AI System exists. Create one only when there is a concrete deployment to represent or verify.

## 11. Minimum Deployment Record Content

When a deployment record is created, it should identify:

- canonical system path;
- canonical system version;
- canonical source commit;
- deployment target family;
- deployment target name or identifier where safe to record;
- deployed version or source basis;
- deployment configuration provenance;
- verification state;
- drift state;
- last verified date or timestamp when applicable;
- verifier or verification authority;
- limitations and evidence notes.

Credentials, secrets, private URLs, tokens, and sensitive account details must not be stored in deployment records.

## 12. Version Alignment Model

Version alignment compares canonical repository version with deployed version or deployed source basis.

Minimum questions:

1. What repository version is canonical?
2. What repository commit is the deployment based on?
3. What version is actually deployed?
4. When was the deployment last verified?
5. Is the deployment aligned, drifted, unverified, not deployed, or unknown?

Version alignment requires evidence. It must not be inferred from intent.

## 13. Drift Model

Priority 4C defines the minimum drift states:

| State | Meaning |
|---|---|
| `aligned` | Verified deployment matches the represented canonical source basis. |
| `drift-detected` | Verified deployment differs materially from the represented canonical source basis. |
| `unverified` | A deployment may exist, but current alignment has not been verified. |
| `not-deployed` | No deployment is represented or known for the system. |
| `unknown` | Repository evidence is insufficient to determine deployment existence or alignment. |

Drift states describe observed deployment alignment, not repository lifecycle.

## 14. Verification State

Verification state records what was checked.

Minimum verification states:

| State | Meaning |
|---|---|
| `not-verified` | No deployment verification has been performed. |
| `verified-aligned` | Verification found the deployment aligned to the represented source basis. |
| `verified-drifted` | Verification found material drift. |
| `verification-blocked` | Verification could not be completed. |
| `not-applicable` | No deployment exists or verification is outside scope. |

Verification must identify evidence, date, and scope when represented.

## 15. Production State

Production state is separate from lifecycle and drift.

Minimum production states:

| State | Meaning |
|---|---|
| `not-deployed` | No production deployment is represented. |
| `unverified-separate` | Production deployment may exist but is outside repository verification. |
| `pilot` | Limited operational use has been approved and represented. |
| `production` | Routine intended use has been approved and represented. |
| `retired` | A deployment was withdrawn from routine use. |

Priority 3 language `UNVERIFIED / SEPARATE` maps conceptually to `unverified-separate`. Existing Systems 1-10 do not need to be edited to adopt this value.

## 16. Synchronization Model

The preferred flow is:

```text
Repository Canonical State
        ->
Repository Validation
        ->
Deployment Candidate
        ->
Deployment Action
        ->
Deployment Verification
        ->
Alignment or Drift State
```

Priority 4C defines this as a conceptual flow. It does not implement synchronization automation.

## 17. Synchronization Direction

Default synchronization direction:

```text
Repository -> Deployment
```

The repository remains canonical.

Round-trip synchronization from deployment back to repository requires a separate architecture decision with conflict handling, provenance, review, and rollback.

## 18. Write and Publication Authority

Repository artifacts do not grant production write authority.

Authorities remain separate:

| Authority | Meaning |
|---|---|
| Repository write authority | Permission to change repository files through governed Git workflow. |
| Deployment write authority | Permission to modify external runtime or platform configuration. |
| Production publishing authority | Permission to make a deployment available for routine intended use. |
| Verification authority | Permission and capability to inspect deployed state and record evidence. |

Possessing one authority does not imply possessing another.

## 19. Deployment Evidence

Acceptable evidence may include:

- platform configuration export;
- deployment record;
- screenshot or reviewed configuration summary;
- source commit recorded at deployment time;
- adapter output manifest;
- verified API response;
- manual verification note with date and verifier;
- PR or release record linking canonical source to deployment action.

User claims may start a review but do not by themselves prove deployment alignment.

## 20. Production Access Boundary

Priority 4C performs architecture and representation work only.

It does not:

- access production Custom GPTs;
- publish GPTs;
- modify connectors or actions;
- call Gmail, Calendar, Excel, or external business systems;
- create secrets;
- deploy wrappers;
- synchronize external platforms;
- inspect private production configuration.

## 21. Backward Compatibility

Systems 1-10 remain valid without modification.

Existing phrases such as `Production deployment state is UNVERIFIED / SEPARATE` remain acceptable historical/prose representation until a future governed migration chooses to adopt structured deployment records.

No current system is retroactively declared deployed, production, aligned, or drifted.

## 22. Priority 4B Compatibility

Priority 4B Validator/intelligence remains unchanged.

Priority 4C properties are documentation-only unless a later Validator extension implements deterministic checks. Potential future checks include deployment-record syntax, allowed drift values, required source commit, and valid canonical system paths.

## 23. Static Smoke Review

| Case | Result |
|---|---|
| Repository system exists, deployment unknown | PASS: use `unknown` or no deployment record. |
| Repository system not deployed | PASS: use `not-deployed` when evidenced. |
| Repository and deployed versions aligned | PASS: use `aligned` only after verification. |
| Deployed version differs from repository | PASS: use `drift-detected` after verification. |
| Runtime capability unavailable | PASS: classify as runtime availability, not system failure. |
| Optional runtime capability available | PASS: may be used without changing core behavior. |
| Deployment target unknown | PASS: deployment state remains `unknown` or `unverified`. |
| Production state unverified | PASS: use `unverified-separate`. |
| User claims deployment without evidence | RISK: record claim as unverified, not aligned. |
| Runtime supports extra tool not required by canonical behavior | PASS: optional runtime capability. |
| System updated in repository after deployment | PASS: may create drift risk until verified. |
| Deployment updated without repository change | PASS: potential drift; repository remains canonical. |
| Multiple deployment targets | PASS: each target needs separate representation when claimed. |
| System has no production deployment | PASS: no record required unless useful. |
| Drift verification cannot be performed | PASS: `verification-blocked` or `unverified`. |

## 24. Deferred Automation

Deferred work includes:

- deployment record template;
- per-system deployment records;
- deployment manifests;
- production configuration export/import;
- automated synchronization;
- drift monitoring;
- Validator rules for deployment records;
- release/v1.0 validation.

## 25. Final Rule

The repository is canonical. A deployment is an observed implementation of that canonical system in a specific runtime environment. Runtime capability, deployment configuration, production state, verification state, and drift state must remain explicit and separate.

## 26. Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.0.0"` | `draft` | Initial Priority 4C operationalization architecture defining runtime, deployment, version alignment, production-state, synchronization, and drift boundaries. |
