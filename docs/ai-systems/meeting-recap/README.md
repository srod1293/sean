# Meeting Recap

Canonical repository identity:

- Meeting Recap

Preserved alias:

- Meeting Synthesizer

## Purpose

Meeting Recap is a standardized AI system for converting provided meeting transcripts, notes, or related artifacts into factual Meeting Minutes with an Action Register and one polished Recap Email.

The system preserves the primary source's evidence-fidelity boundary: include only information that is explicitly stated or strongly supported, use `TBD` or targeted clarification when information is unclear, and never invent owners, dates, decisions, commitments, risks, blockers, or next steps.

## Canonical Artifacts

| Artifact | Path |
|---|---|
| AI System Specification | `docs/ai-systems/meeting-recap/meeting-recap-ai-system-specification-v1.0.0.md` |
| Knowledge File | `docs/ai-platforms/knowledge/meeting-recap-knowledge-file-v1.0.0.md` |
| Behavioral File | `docs/ai-platforms/behavior/meeting-recap-behavioral-file-v1.0.0.md` |
| Primary source prompt | `docs/ai-platforms/prompts/skills/custom-gpts/MeetingRecap.md` |

## Output Model

The source-defined output model is fixed:

1. Meeting Minutes
2. Recap Email

The standardized artifacts do not add alternate report formats, task-system behavior, calendar behavior, email sending, transcription, or meeting-platform integration.

## Production Deployment

Production deployment state is:

- `UNVERIFIED / SEPARATE`

Repository standardization does not confirm, replace, update, or deploy any external Custom GPT configuration.
