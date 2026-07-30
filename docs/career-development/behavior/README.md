# Career Development Behavior

## Purpose

This directory contains versioned behavioral artifacts that define how career-development assistants perform work.

Behavioral artifacts may document operating rules, workflow requirements, decision logic, approval controls, repository interaction policies, and other execution requirements.

This directory complements the reusable reference material stored in `../knowledge/`.

## Contents

Appropriate contents include:

- versioned assistant instruction snapshots
- workflow and decision rules
- repository interaction policies
- preparation and publication controls
- approval-gate requirements
- content-processing behavior
- operational constraints
- behavioral release notes or change records

## Storage Rules

Files in this directory should:

- define or document assistant behavior;
- preserve consequential approval and publication controls;
- identify their applicable version when behavior changes materially;
- avoid duplicating domain-reference material maintained in `../knowledge/`;
- avoid storing passwords, access tokens, API keys, or other credentials;
- remain consistent with the repository's approved YAML Markdown standard.

Reference standards, schemas, mappings, and reusable domain knowledge belong in `../knowledge/`.

## Related Directories

| Directory | Repository purpose |
|---|---|
| `../knowledge/` | Reusable standards and reference knowledge |
| `../training/` | Individual training and learning records |
| `../applied-learning/` | Confirmed application of learning |
| `../certifications/` | Certification records |
| `../source-notes/` | Approved supporting source material |

## Current Status

This directory has been created to preserve future versioned behavior artifacts associated with the Career Development Log GPT.

The active Builder instructions remain configured in the Custom GPT Builder until an approved repository snapshot is added here.