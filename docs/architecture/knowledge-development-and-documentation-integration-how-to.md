# Knowledge Development and Documentation Integration How-To

## Purpose and repository context

Use this guide in the VS Code Project for new additions to the private `seanrpar/sean` repository. Turn approved source material into reusable, attributable knowledge, document professional learning and its application, and preserve a clear review trail. Foundational refinement addresses repository-wide defects and governance changes. This workstream handles individual additions and updates under the existing standards.

The December 2026 closeout starts from `fe05a21`. For every new task, verify the actual approved `main` and read the current [documentation index](../README.md), [Repository Standards](05-repository-standards.md), [Metadata Standard](03-metadata-standard.md), [Relationship Model](04-relationship-model.md), [navigation standard](09-readme-navigation-standard.md), and relevant family authority. Start from clean, synchronized `main` and work on a dedicated branch. Keep other work separate.

## Intake, extraction, and placement

1. Supply actual source material or an accessible, approved reference and a clear development objective. Record provenance, intended audience, and disclosure limits. If the source is unavailable, resolve that gap before drafting.
2. Extract the source's claims, examples, and evidence. Record assumptions and unresolved questions. Add synthesis, practical applications, and professional significance with clear attribution. Distinguish source evidence from interpretation. Use only information approved for this repository.
3. Search related content, canonical sources, and the nearest index. Extend an existing artifact when it already serves the purpose. Select a [template](../../templates/README.md) and the established content family. Ordinary notes and navigation can use supporting Markdown. Governed knowledge and behavioral artifacts follow their family contracts. Executable work needs its own authorized scope and applicable tests.
4. Draft or update the proposed files. Apply governed metadata, controlled values, lifecycle, and versioning where required. Use approved stable IDs for governed relationships and relative links for navigation. Escalate unresolved governed identity instead of creating an ID. Add a link to the closest index where readers need it.
5. For an AI System, read the [family index](../ai-systems/README.md) and [Specification Standard](../ai-systems/ai-system-specification-standard.md). Keep lifecycle separate from authority. Preserve exactly one canonical baseline, declare candidate coexistence through the package README, and validate each version and its companions independently. Seek separate approval for promotion.
6. Run the [risk-based validation matrix](README.md#risk-based-validation-matrix) for the change. Supporting Markdown normally needs source, placement, formatting, link, disclosure, and scope checks. Governed artifacts and executable changes require their applicable validation. Report each outcome as Passed, Failed, Expected rejection, Warning, Not performed, or Blocked.

## Responsibilities and controlled publication

- **ChatGPT** helps extract, synthesize, and critique material supplied for the task.
- **Codex** reads current repository standards, searches existing content, proposes and edits the authorized files, and performs scoped validation. Use the [reusable integration prompt](../../templates/repository-integration-prompt.md).
- **VS Code** is the workspace for reading files, reviewing the draft, and inspecting the diff.
- **Git** records the baseline, exact reviewed paths, commit, and local synchronization.
- **GitHub** hosts the approved branch, pull request, required checks and reviews, and merge record.
- **Human owners** approve scope, disclosure, metadata decisions, and publication. Keep repository integration and artifact release decisions explicit.

Return a source and objective summary, placement and classification decisions, draft files and navigation changes, validation results and exceptions, and an exact proposed staging allowlist. After human scope approval, stage explicit paths, compare the staged diff with the allowlist, and verify the commit. After publication authorization, publish only the approved branch and use the GitHub pull request workflow. Verify required checks and approvals, merge when authorized, then fast-forward local `main` and verify a clean, synchronized state.

An addition is ready for review once the proposed content, approved source attribution, applicable governance, validation evidence, and exact file scope are available. Integration is complete when the approved changes are merged, navigation is correct, and local and remote `main` agree. Track deferred artifact work separately.

## Local validation environment

For the Windows workspace used during refinement, the isolated Python 3.12.6 environment is under the local user profile at `.virtualenvs/sean-1-validation-py312`. Verify the environment and dependency integrity before use. Follow the documented [Validator](../../tools/repository-validator/README.md#local-development) and [Wrapper](../../tools/career-log-wrapper/README.md#run-tests) instructions as applicable. Keep user-specific absolute paths in local workspace instructions.
