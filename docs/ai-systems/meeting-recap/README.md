---
version_authority:
  "1.0.0":
    authority: canonical
    specification: meeting-recap-ai-system-specification-v1.0.0.md
    knowledge: docs/ai-platforms/knowledge/meeting-recap-knowledge-file-v1.0.0.md
    behavior: docs/ai-platforms/behavior/meeting-recap-behavioral-file-v1.0.0.md
    source:
      path: docs/ai-platforms/prompts/skills/custom-gpts/MeetingRecap.md
      revision: f4a59e4c433bebc4e0a295341454de3aeecf76e9
  "1.1.0":
    authority: candidate
    specification: meeting-recap-ai-system-specification-v1.1.0.md
    knowledge: docs/ai-platforms/knowledge/meeting-recap-knowledge-file-v1.1.0.md
    behavior: docs/ai-platforms/behavior/meeting-recap-behavioral-file-v1.1.0.md
    source:
      path: docs/ai-platforms/prompts/skills/custom-gpts/meeting-recap-v1.1.0.md
---

# Meeting Recap

Canonical repository identity:

- Meeting Recap

Preserved alias:

- Meeting Synthesizer

## Canonical baseline v1.0.0

Meeting Recap converts supplied meeting material into Meeting Minutes with an Action Register, followed by one Recap Email. The v1.0.0 package remains the canonical baseline for this refinement. Its existing artifact metadata records `review`.

The baseline and its companions have unresolved governed IDs under the review-stage package policy. Canonical baseline authority governs routing. Publication still requires the applicable governed IDs and release approval.

| Artifact | Source |
|---|---|
| AI System Specification | [v1.0.0 specification](meeting-recap-ai-system-specification-v1.0.0.md) |
| Knowledge File | [v1.0.0 knowledge](../../ai-platforms/knowledge/meeting-recap-knowledge-file-v1.0.0.md) |
| Behavioral File | [v1.0.0 behavior](../../ai-platforms/behavior/meeting-recap-behavioral-file-v1.0.0.md) |
| Source prompt | [Baseline prompt at the pinned Git revision](https://github.com/seanrpar/sean/blob/f4a59e4c433bebc4e0a295341454de3aeecf76e9/docs/ai-platforms/prompts/skills/custom-gpts/MeetingRecap.md) |

The pinned prompt is also available locally with `git show f4a59e4c433bebc4e0a295341454de3aeecf76e9:docs/ai-platforms/prompts/skills/custom-gpts/MeetingRecap.md`.

## Release candidate v1.1.0

The candidate is noncanonical, with lifecycle status `review` and unresolved governed IDs. Promotion requires explicit approval.

| Artifact | Source |
|---|---|
| AI System Specification | [v1.1.0 specification](meeting-recap-ai-system-specification-v1.1.0.md) |
| Knowledge File | [v1.1.0 knowledge](../../ai-platforms/knowledge/meeting-recap-knowledge-file-v1.1.0.md) |
| Behavioral File | [v1.1.0 behavior](../../ai-platforms/behavior/meeting-recap-behavioral-file-v1.1.0.md) |
| Source prompt | [v1.1.0 candidate prompt](../../ai-platforms/prompts/skills/custom-gpts/meeting-recap-v1.1.0.md) |

The candidate produces Meeting Minutes with an Action Register, one Recap Email, then one Daily Rollup Record per meeting. The rollup derives only from the completed first two outputs and is suitable for transfer to a separate Weekly Hub conversation. Weekly Hub and the Friday Weekly Brief remain external.

## Production Deployment

Production deployment state is:

- `UNVERIFIED / SEPARATE`

Repository standardization does not confirm, replace, update, or deploy any external Custom GPT configuration.
