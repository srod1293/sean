"""Explicit, non-discovering validation of Package 2A registry projections."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any, Mapping
import unicodedata

from .models import (
    ArtifactFamilyProjection,
    CompatibilityEntry,
    CompatibilityProjection,
    ConfigurationDiagnostic,
    ControlledValue,
    ControlledValuesProjection,
    FamilyScopeArtifact,
    ProjectionEnvelope,
    ProjectionLoadResult,
    ProjectionReference,
    ProjectionSet,
    RegistryProjectionMetadata,
    RuleDefinition,
    RulesProjection,
)
from .parsing import ParsingError, safe_load_mapping, separate_front_matter
from .schema_validation import UnsupportedSchemaError, validate_schema


class RegistryLoadError(ValueError):
    """Raised when a requested projection cannot be loaded safely."""


REGISTRY_PATHS = {
    "artifact-families": "tools/repository-validator/registries/artifact-families.yaml",
    "compatibility": "tools/repository-validator/registries/compatibility.yaml",
    "controlled-values": "tools/repository-validator/registries/controlled-values.yaml",
    "rules": "tools/repository-validator/registries/rules.yaml",
}
SCHEMA_PATHS = {
    name: f"tools/repository-validator/schemas/{name}.schema.json"
    for name in REGISTRY_PATHS
}
ENVELOPE_SCHEMA_PATH = "tools/repository-validator/schemas/registry-projection.schema.json"
RELEASED_RULE_IDS = frozenset(
    {
        "VAL-AIS-001", "VAL-AIS-002", "VAL-AIS-003", "VAL-AIS-004",
        "VAL-CFG-001", "VAL-COMPAT-001", "VAL-COMPAT-002", "VAL-CTX-001",
        "VAL-CTX-003", "VAL-CTX-004", "VAL-FAM-001", "VAL-FAM-002", "VAL-FAM-101",
        "VAL-ID-004", "VAL-MD-001", "VAL-META-001", "VAL-META-002",
        "VAL-META-003", "VAL-META-005", "VAL-PATH-001", "VAL-PATH-002",
        "VAL-REG-001", "VAL-REG-002", "VAL-REG-003", "VAL-REG-004",
        "VAL-VER-001", "VAL-VER-002",
        "VAL-YAML-001", "VAL-YAML-002", "VAL-YAML-003", "VAL-YAML-004",
        "VAL-YAML-005",
    }
)
ARCHITECTURE_PATHS = (
    "docs/architecture/01-platform-vision.md",
    "docs/architecture/02-knowledge-object-model.md",
    "docs/architecture/03-metadata-standard.md",
    "docs/architecture/04-relationship-model.md",
    "docs/architecture/05-repository-standards.md",
    "docs/architecture/06-retrieval-strategy.md",
    "docs/architecture/07-platform-adapter-model.md",
    "docs/architecture/08-governance-model.md",
    "docs/architecture/09-readme-navigation-standard.md",
    "docs/architecture/README.md",
)
COMPATIBILITY_RULES = (
    "VAL-COMPAT-001", "VAL-REG-002", "VAL-VER-002",
)
OBJECT_TYPES = (
    "ai-system-specification", "applied-learning-record", "architecture",
    "framework", "guide", "index", "learning-record", "prompt", "reference",
    "source-note", "standard", "template",
)
LIFECYCLES = ("approved", "archived", "draft", "published", "review")
FAMILY_CLASSIFICATIONS = (
    "supporting-context", "policy-authority", "policy-authority",
    "policy-authority", "policy-authority", "policy-authority",
    "policy-authority", "policy-authority", "compatibility-evidence",
    "policy-authority",
)
COMPATIBILITY_FORMS = (
    (
        "core-field-order", ("id", "object_type", "title", "status"),
        ("title", "id", "object_type", "status"), "8. Canonical Core Field Order",
    ),
    ("object-type", "architecture-standard", "standard", "14. Object-Type Migration"),
    (
        "version", "0.1",
        "Migrate through a separately governed revision to quoted three-part SemVer; do not invent a replacement version.",
        "17. Semantic Versioning",
    ),
)


# Explicit, reviewable Package 2A contract. These literals are independent of
# the projections being validated. Equality is over parsed semantic data, so
# YAML formatting, key order, BOM, and newline style remain non-normative.
EXPECTED_RULE_ENVELOPE = {'registry_name': 'rules',
 'schema_version': '1.0.0',
 'projection_version': '1.0.0',
 'owner': 'Repository Architecture',
 'authorities': [{'governing_id': 'ARC-MET-001',
                  'path': 'docs/architecture/03-metadata-standard.md',
                  'section': '21. Validation Layers',
                  'expected_version': '2.1.0',
                  'owner': 'Repository Architecture',
                  'reference_type': 'policy-authority'},
                 {'governing_id': None,
                  'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                  'section': 'Decision 3 — Rule Identifiers, Severities, and Exit Codes',
                  'expected_version': '1.0.0',
                  'owner': None,
                  'reference_type': 'implementation-governance'}]}


EXPECTED_ARTIFACT_FAMILIES = {'registry_name': 'artifact-families',
 'schema_version': '1.0.0',
 'projection_version': '1.0.0',
 'owner': 'Repository Architecture',
 'authorities': [{'governing_id': 'ARC-MET-001',
                  'path': 'docs/architecture/03-metadata-standard.md',
                  'section': '4. Managed Artifacts and Supporting Documentation',
                  'expected_version': '2.1.0',
                  'owner': 'Repository Architecture',
                  'reference_type': 'policy-authority'},
                 {'governing_id': 'ARC-INDEX-001',
                  'path': 'docs/architecture/README.md',
                  'section': 'Architecture Document Set',
                  'expected_version': '2.0.0',
                  'owner': 'Repository Architecture',
                  'reference_type': 'scope-evidence'}],
 'families': [{'family_id': 'architecture',
               'owner': 'Repository Architecture',
               'scope_mode': 'exact-path-allowlist',
               'artifacts': [{'path': 'docs/architecture/01-platform-vision.md', 'classification': 'supporting-context', 'authority_id': None, 'expected_version': None},
                             {'path': 'docs/architecture/02-knowledge-object-model.md', 'classification': 'policy-authority', 'authority_id': 'ARC-KOM-001', 'expected_version': '2.1.0'},
                             {'path': 'docs/architecture/03-metadata-standard.md', 'classification': 'policy-authority', 'authority_id': 'ARC-MET-001', 'expected_version': '2.1.0'},
                             {'path': 'docs/architecture/04-relationship-model.md', 'classification': 'policy-authority', 'authority_id': 'ARC-REL-001', 'expected_version': '1.2.0'},
                             {'path': 'docs/architecture/05-repository-standards.md', 'classification': 'policy-authority', 'authority_id': 'ARC-REP-001', 'expected_version': '1.1.0'},
                             {'path': 'docs/architecture/06-retrieval-strategy.md', 'classification': 'policy-authority', 'authority_id': 'ARC-RET-001', 'expected_version': '1.1.0'},
                             {'path': 'docs/architecture/07-platform-adapter-model.md', 'classification': 'policy-authority', 'authority_id': 'ARC-ADP-001', 'expected_version': '1.1.0'},
                             {'path': 'docs/architecture/08-governance-model.md', 'classification': 'policy-authority', 'authority_id': 'ARC-GOV-001', 'expected_version': '2.0.0'},
                             {'path': 'docs/architecture/09-readme-navigation-standard.md', 'classification': 'compatibility-evidence', 'authority_id': None, 'expected_version': None},
                             {'path': 'docs/architecture/README.md', 'classification': 'policy-authority', 'authority_id': 'ARC-INDEX-001', 'expected_version': '2.0.0'}],
               'excluded_paths': ['docs/architecture/repository-metadata-standard.md']}]}


EXPECTED_COMPATIBILITY = {'registry_name': 'compatibility',
 'schema_version': '1.0.0',
 'projection_version': '1.0.0',
 'owner': 'Repository Architecture',
 'authorities': [{'governing_id': 'ARC-MET-001',
                  'path': 'docs/architecture/03-metadata-standard.md',
                  'section': '9. Compatibility Period',
                  'expected_version': '2.1.0',
                  'owner': 'Repository Architecture',
                  'reference_type': 'policy-authority'},
                 {'governing_id': None,
                  'path': 'docs/architecture/09-readme-navigation-standard.md',
                  'section': None,
                  'expected_version': None,
                  'owner': None,
                  'reference_type': 'compatibility-evidence'}],
 'compatibility_entries': [{'entry_id': 'architecture-readme-legacy-core-order',
                            'kind': 'core-field-order',
                            'evidence_path': 'docs/architecture/09-readme-navigation-standard.md',
                            'scope_paths': ['docs/architecture/09-readme-navigation-standard.md'],
                            'legacy_form': ['id', 'object_type', 'title', 'status'],
                            'canonical_treatment': ['title', 'id', 'object_type', 'status'],
                            'policy_authority': {'governing_id': 'ARC-MET-001',
                                                 'path': 'docs/architecture/03-metadata-standard.md',
                                                 'section': '8. Canonical Core Field Order',
                                                 'expected_version': '2.1.0',
                                                 'owner': 'Repository Architecture',
                                                 'reference_type': 'policy-authority'},
                            'rule_id': 'VAL-COMPAT-001',
                            'severity': 'WARNING',
                            'repository-compatible': 'permitted',
                            'repository-validated': 'not permitted',
                            'owner': 'Repository Architecture',
                            'removal_authority': 'Repository Owner',
                            'exit_criteria_section': '9. Compatibility Period'},
                           {'entry_id': 'architecture-readme-legacy-object-type',
                            'kind': 'object-type',
                            'evidence_path': 'docs/architecture/09-readme-navigation-standard.md',
                            'scope_paths': ['docs/architecture/09-readme-navigation-standard.md'],
                            'legacy_form': 'architecture-standard',
                            'canonical_treatment': 'standard',
                            'policy_authority': {'governing_id': 'ARC-MET-001',
                                                 'path': 'docs/architecture/03-metadata-standard.md',
                                                 'section': '14. Object-Type Migration',
                                                 'expected_version': '2.1.0',
                                                 'owner': 'Repository Architecture',
                                                 'reference_type': 'policy-authority'},
                            'rule_id': 'VAL-REG-002',
                            'severity': 'WARNING',
                            'repository-compatible': 'permitted',
                            'repository-validated': 'not permitted',
                            'owner': 'Repository Architecture',
                            'removal_authority': 'Repository Owner',
                            'exit_criteria_section': '9. Compatibility Period'},
                           {'entry_id': 'architecture-readme-legacy-version',
                            'kind': 'version',
                            'evidence_path': 'docs/architecture/09-readme-navigation-standard.md',
                            'scope_paths': ['docs/architecture/09-readme-navigation-standard.md'],
                            'legacy_form': '0.1',
                            'canonical_treatment': 'Migrate through a separately governed revision to quoted three-part SemVer; do not invent a replacement version.',
                            'policy_authority': {'governing_id': 'ARC-MET-001',
                                                 'path': 'docs/architecture/03-metadata-standard.md',
                                                 'section': '17. Semantic Versioning',
                                                 'expected_version': '2.1.0',
                                                 'owner': 'Repository Architecture',
                                                 'reference_type': 'policy-authority'},
                            'rule_id': 'VAL-VER-002',
                            'severity': 'WARNING',
                            'repository-compatible': 'permitted',
                            'repository-validated': 'not permitted',
                            'owner': 'Repository Architecture',
                            'removal_authority': 'Repository Owner',
                            'exit_criteria_section': '9. Compatibility Period'}]}


EXPECTED_CONTROLLED_VALUES = {'registry_name': 'controlled-values',
 'schema_version': '1.0.0',
 'projection_version': '1.0.0',
 'owner': 'Repository Architecture',
 'authorities': [{'governing_id': 'ARC-MET-001',
                  'path': 'docs/architecture/03-metadata-standard.md',
                  'section': '13. Canonical Object-Type Registry',
                  'expected_version': '2.1.0',
                  'owner': 'Repository Architecture',
                  'reference_type': 'policy-authority'},
                 {'governing_id': 'ARC-MET-001',
                  'path': 'docs/architecture/03-metadata-standard.md',
                  'section': '15. Universal Lifecycle',
                  'expected_version': '2.1.0',
                  'owner': 'Repository Architecture',
                  'reference_type': 'policy-authority'}],
 'core_field_order': ['title', 'id', 'object_type', 'status'],
 'semantic_version_pattern': '^[0-9]+\\.[0-9]+\\.[0-9]+$',
 'object_types': [{'value': 'ai-system-specification',
                   'meaning': "A platform-independent specification defining an AI system's authoritative behavior, responsibilities, controls, dependencies, limitations, and implementation contract",
                   'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'applied-learning-record', 'meaning': 'Record of confirmed application of learning', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'architecture',
                   'meaning': 'Foundational architecture or design decision that is not itself a normative standard',
                   'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'framework', 'meaning': 'Reusable organization of concepts or capabilities', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'guide', 'meaning': 'Explanatory or procedural guidance', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'index', 'meaning': 'Managed navigation and discovery artifact', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'learning-record', 'meaning': 'Record of a learning event or lesson', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'prompt', 'meaning': 'Reusable AI prompt or instruction set', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'reference', 'meaning': 'Durable reference material', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'source-note', 'meaning': 'Source-derived evidence or reference notes', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'standard', 'meaning': 'Required conventions, rules, or governed behavior', 'authority_section': '13. Canonical Object-Type Registry'},
                  {'value': 'template', 'meaning': 'Governed reusable starting artifact', 'authority_section': '13. Canonical Object-Type Registry'}],
 'lifecycles': [{'value': 'approved', 'meaning': 'Accepted as authoritative', 'authority_section': '15. Universal Lifecycle'},
                {'value': 'archived', 'meaning': 'Retained but no longer active guidance', 'authority_section': '15. Universal Lifecycle'},
                {'value': 'draft', 'meaning': 'Being developed and may contain unresolved work', 'authority_section': '15. Universal Lifecycle'},
                {'value': 'published', 'meaning': 'Approved and active for routine intended use', 'authority_section': '15. Universal Lifecycle'},
                {'value': 'review', 'meaning': 'Structurally ready for deliberate evaluation', 'authority_section': '15. Universal Lifecycle'}]}


EXPECTED_RULES_1 = ({'rule_id': 'VAL-CFG-001',
  'title': 'Registry or registry-schema configuration is malformed.',
  'classification': 'internal-configuration-diagnostic',
  'layer': 'Registry configuration',
  'severity': 'not-applicable',
  'authority': [{'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 2 — Machine-Readable Registry Model',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 3 — Rule Identifiers, Severities, and Exit Codes',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '13. Rule Identifier Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '14. Registry Projection Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '33. Error Handling and Internal Failures',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Correct the governed projection or schema and rerun projection validation.',
  'package_2a_treatment': 'projection-validation',
  'release_status': 'released'},
 {'rule_id': 'VAL-COMPAT-001',
  'title': 'Legacy core order is readable during current compatibility.',
  'classification': 'artifact-validation-rule',
  'layer': 'Core metadata',
  'severity': 'WARNING',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '9. Compatibility Period',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Migrate the core fields to canonical order through a governed revision.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-COMPAT-002',
  'title': 'Strict mode rejects a warning-only legacy form.',
  'classification': 'artifact-validation-rule',
  'layer': 'Compatibility',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '24. Backward Compatibility and Migration',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 6 — Compatibility Configuration',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Migrate the legacy form to its canonical contract before strict validation.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-CTX-001',
  'title': 'Repository context is unavailable.',
  'classification': 'repository-context diagnostic',
  'layer': 'Repository/context',
  'severity': 'BLOCKING',
  'authority': [{'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 3 — Rule Identifiers, Severities, and Exit Codes',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 4 — Managed-Family Discovery',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 7 — Warnings and Repository-Validated Readiness',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 8 — Report-Output Policy',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '13. Rule Identifier Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '16. Artifact-Family Registry',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '21. Readiness Claims',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '26. Repository Context Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '34. Implementation Phases',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Supply an existing explicit repository root satisfying the governed repository-context contract and rerun repository-context discovery.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-CTX-003',
  'title': 'Canonical authority version drift is detected.',
  'classification': 'projection-context-diagnostic',
  'layer': 'Registry/projection context',
  'severity': 'BLOCKING',
  'authority': [{'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 2 — Machine-Readable Registry Model',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Align the projection with the exact approved authority version through governed review.',
  'package_2a_treatment': 'projection-validation',
  'release_status': 'released'},
 {'rule_id': 'VAL-CTX-004',
  'title': "A registry's cited canonical authority is unavailable.",
  'classification': 'projection-context-diagnostic',
  'layer': 'Registry/projection context',
  'severity': 'BLOCKING',
  'authority': [{'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 2 — Machine-Readable Registry Model',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '14. Registry Projection Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Restore the exact cited authority or change the projection through separately approved governance.',
  'package_2a_treatment': 'projection-validation',
  'release_status': 'released'},
 {'rule_id': 'VAL-FAM-001',
  'title': 'Artifact family cannot be resolved.',
  'classification': 'artifact-validation-rule',
  'layer': 'Family',
  'severity': 'BLOCKING',
  'authority': [{'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 4 — Managed-Family Discovery',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '16. Artifact-Family Registry',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Validate an explicitly registered managed-family artifact or update family projections through approved governance.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-FAM-002',
  'title': 'Artifact matches multiple families.',
  'classification': 'artifact-validation-rule',
  'layer': 'Family',
  'severity': 'ERROR',
  'authority': [{'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 4 — Managed-Family Discovery',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '16. Artifact-Family Registry',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Correct overlapping governed family projections through approved governance.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-FAM-101',
  'title': 'Architecture-family field is missing.',
  'classification': 'artifact-validation-rule',
  'layer': 'Family',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '10.1 Architecture-Family Requirements',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '11. Supplemental Metadata',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
 'remediation': 'Add the missing Architecture-family field with governed meaning.',
 'package_2a_treatment': 'catalog-only',
 'release_status': 'released'},
 {'rule_id': 'VAL-ID-004',
  'title': 'Live ID is duplicated',
  'classification': 'artifact-validation-rule',
  'layer': 'Repository',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7.2 `id`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '18. Identifier and Namespace Governance',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '21. Validation Layers',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md',
                 'section': 'Decision 5 — Historical Identifier Non-Reuse',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Resolve the duplicate live identity through governed identity review.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-MD-001',
  'title': 'Markdown fence is unbalanced.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-REP-001',
                 'path': 'docs/architecture/05-repository-standards.md',
                 'section': 'Code and Command Formatting',
                 'expected_version': '1.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
 'remediation': 'Close the unmatched Markdown code fence.',
 'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-META-001',
  'title': 'Universal core order is invalid.',
  'classification': 'artifact-validation-rule',
  'layer': 'Core metadata',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '8. Canonical Core Field Order',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Place title, id, object_type, and status first in canonical order.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'})

EXPECTED_RULES_2 = ({'rule_id': 'VAL-META-002',
  'title': 'Required core field is missing.',
  'classification': 'artifact-validation-rule',
  'layer': 'Core metadata',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7. Universal Core Metadata',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Add the missing universal core field.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-META-003',
  'title': 'Required field is blank without an approved draft exception.',
  'classification': 'artifact-validation-rule',
  'layer': 'Core metadata',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '19.1 Required Fields',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Supply the required value or use only an explicitly approved draft exception.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-META-005',
  'title': 'A universal core field has an invalid YAML type.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural/core metadata',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '6. YAML Front Matter',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7. Universal Core Metadata',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7.1 `title`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7.2 `id`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7.3 `object_type`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7.4 `status`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
 'remediation': 'Represent the affected universal core field as a scalar string conforming to its canonical field contract.',
 'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-PATH-001',
  'title': 'Canonical path is invalid',
  'classification': 'artifact-validation-rule',
  'layer': 'Repository',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '11.3 `canonical_path`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '21. Validation Layers',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '13. Rule Identifier Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': "Replace canonical_path with the governed repository-relative POSIX path identifying the artifact's expected repository location.",
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-PATH-002',
  'title': 'Canonical path does not match repository location',
  'classification': 'artifact-validation-rule',
  'layer': 'Repository',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '11.3 `canonical_path`',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '21. Validation Layers',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': None,
                 'path': 'tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md',
                 'section': '13. Rule Identifier Contract',
                 'expected_version': '1.0.0',
                 'owner': None,
                 'reference_type': 'implementation-governance'}],
  'remediation': 'Update governed metadata or move the artifact through governed review so canonical_path and repository location agree.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-REG-001',
  'title': 'Object type is unsupported.',
  'classification': 'artifact-validation-rule',
  'layer': 'Registry',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '13. Canonical Object-Type Registry',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Use an approved canonical object type.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-REG-002',
  'title': 'Legacy object type is accepted through compatibility.',
  'classification': 'artifact-validation-rule',
  'layer': 'Registry',
  'severity': 'WARNING',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '14. Object-Type Migration',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Migrate the legacy object type to its canonical replacement.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-REG-003',
  'title': 'Lifecycle value is unsupported.',
  'classification': 'artifact-validation-rule',
  'layer': 'Registry',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '15. Universal Lifecycle',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Use an approved universal lifecycle value.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-REG-004',
  'title': 'Legacy lifecycle requires migration.',
  'classification': 'artifact-validation-rule',
  'layer': 'Registry',
  'severity': 'WARNING',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '16. Domain Status Migration',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Determine actual governance state and migrate through separately approved family policy.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'})


EXPECTED_RULES_3 = ({'rule_id': 'VAL-VER-001',
  'title': 'Semantic version is invalid.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '17. Semantic Versioning',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Use a quoted three-part semantic version.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-VER-002',
  'title': 'Legacy two-part version is accepted through compatibility.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'WARNING',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '17. Semantic Versioning',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Migrate through a governed revision to quoted three-part SemVer without inventing a replacement version.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-YAML-001',
  'title': 'YAML opening delimiter is not line 1.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '6. YAML Front Matter',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Place the opening YAML delimiter on the first line.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-YAML-002',
  'title': 'YAML closing delimiter is missing.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '6. YAML Front Matter',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Add the required closing YAML delimiter.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-YAML-003',
  'title': 'YAML is malformed.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '6. YAML Front Matter',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Correct the YAML syntax.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-YAML-004',
  'title': 'YAML key is duplicated.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '6. YAML Front Matter',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Keep exactly one occurrence of each YAML key.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'},
 {'rule_id': 'VAL-YAML-005',
  'title': 'YAML front matter root is not a mapping.',
  'classification': 'artifact-validation-rule',
  'layer': 'Structural',
  'severity': 'ERROR',
  'authority': [{'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '6. YAML Front Matter',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'},
                {'governing_id': 'ARC-MET-001',
                 'path': 'docs/architecture/03-metadata-standard.md',
                 'section': '7. Universal Core Metadata',
                 'expected_version': '2.1.0',
                 'owner': 'Repository Architecture',
                 'reference_type': 'policy-authority'}],
  'remediation': 'Replace the non-mapping root with a YAML mapping of named metadata fields conforming to the canonical metadata contract.',
  'package_2a_treatment': 'catalog-only',
  'release_status': 'released'})

EXPECTED_RULES_4B = (
    {'rule_id': 'VAL-AIS-001',
     'title': 'AI System package README is missing.',
     'classification': 'artifact-validation-rule',
     'layer': 'Repository',
     'severity': 'ERROR',
     'authority': [{'governing_id': None,
                    'path': 'docs/ai-systems/ai-system-specification-standard.md',
                    'section': '5. Canonical Routing and Filenames',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'},
                   {'governing_id': None,
                    'path': 'docs/ai-systems/README.md',
                    'section': 'Canonical Routing',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'}],
     'remediation': 'Add the required domain README.md for the AI System package or remove the incomplete package through governed review.',
     'package_2a_treatment': 'catalog-only',
     'release_status': 'released'},
    {'rule_id': 'VAL-AIS-002',
     'title': 'AI System package specification coverage or version authority is invalid.',
     'classification': 'artifact-validation-rule',
     'layer': 'Repository',
     'severity': 'ERROR',
     'authority': [{'governing_id': None,
                    'path': 'docs/ai-systems/ai-system-specification-standard.md',
                    'section': '5. Canonical Routing and Filenames',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'},
                   {'governing_id': None,
                    'path': 'docs/ai-systems/README.md',
                    'section': 'Canonical Routing',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'}],
     'remediation': 'Provide exactly one canonical baseline and explicitly declare every candidate version in the package index.',
     'package_2a_treatment': 'catalog-only',
     'release_status': 'released'},
    {'rule_id': 'VAL-AIS-003',
     'title': 'AI System Specification family metadata is invalid.',
     'classification': 'artifact-validation-rule',
     'layer': 'Family',
     'severity': 'ERROR',
     'authority': [{'governing_id': None,
                    'path': 'docs/ai-systems/ai-system-specification-standard.md',
                    'section': '6. Universal Core Metadata',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'},
                   {'governing_id': None,
                    'path': 'docs/ai-systems/ai-system-specification-standard.md',
                    'section': '7. Required Family Metadata',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'}],
     'remediation': 'Align the AI System Specification with required family metadata before package validation.',
     'package_2a_treatment': 'catalog-only',
     'release_status': 'released'},
    {'rule_id': 'VAL-AIS-004',
     'title': 'AI System Specification package metadata is inconsistent.',
     'classification': 'artifact-validation-rule',
     'layer': 'Repository',
     'severity': 'ERROR',
     'authority': [{'governing_id': None,
                    'path': 'docs/ai-systems/ai-system-specification-standard.md',
                    'section': '5. Canonical Routing and Filenames',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'},
                   {'governing_id': None,
                    'path': 'docs/ai-systems/ai-system-specification-standard.md',
                    'section': '7. Required Family Metadata',
                    'expected_version': '1.0.0',
                    'owner': 'Repository Architecture',
                    'reference_type': 'policy-authority'}],
     'remediation': 'Align identity, domain, version, canonical_path, filename, and version-specific references through governed review.',
     'package_2a_treatment': 'catalog-only',
     'release_status': 'released'},
)

EXPECTED_RULES = EXPECTED_RULES_4B + EXPECTED_RULES_1 + EXPECTED_RULES_2 + EXPECTED_RULES_3


def read_registry_mapping(path: Path) -> Mapping[str, Any]:
    """Read one explicitly requested projection without repository scans."""

    try:
        text = path.read_text(encoding="utf-8").lstrip("\ufeff")
    except (OSError, UnicodeError) as exc:
        raise RegistryLoadError("Registry projection is unreadable.") from exc
    try:
        return safe_load_mapping(text)
    except ParsingError as exc:
        raise RegistryLoadError("Registry projection is malformed or unsafe.") from exc


def _reference(raw: Mapping[str, Any]) -> ProjectionReference:
    return ProjectionReference(
        path=raw["path"], reference_type=raw.get("reference_type", "policy-authority"),
        section=raw.get("section"), governing_id=raw.get("governing_id"),
        expected_version=raw.get("expected_version"), owner=raw.get("owner"),
    )


def extract_projection_metadata(mapping: Mapping[str, Any]) -> RegistryProjectionMetadata:
    """Extract foundation metadata while preserving Package 1 compatibility."""

    required = ("registry_name", "schema_version", "projection_version", "owner")
    missing = [name for name in required if not isinstance(mapping.get(name), str) or not mapping[name].strip()]
    raw_authorities = mapping.get("authorities")
    if missing or not isinstance(raw_authorities, list) or not raw_authorities:
        raise RegistryLoadError("Registry projection metadata is incomplete.")
    authorities: list[ProjectionReference] = []
    allowed = {"governing_id", "path", "section", "expected_version", "owner", "reference_type"}
    for raw in raw_authorities:
        if not isinstance(raw, dict) or set(raw) - allowed or not isinstance(raw.get("path"), str) or not raw["path"].strip():
            raise RegistryLoadError("Registry authority metadata is malformed.")
        for name in ("governing_id", "section", "expected_version", "owner", "reference_type"):
            value = raw.get(name)
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise RegistryLoadError(f"Registry authority field {name!r} must be a nonblank string or null.")
        authorities.append(_reference(raw))
    return RegistryProjectionMetadata(
        registry_name=mapping["registry_name"], schema_version=mapping["schema_version"],
        projection_version=mapping["projection_version"], owner=mapping["owner"],
        authorities=tuple(authorities),
    )


def _envelope(mapping: Mapping[str, Any]) -> ProjectionEnvelope:
    return ProjectionEnvelope(
        registry_name=mapping["registry_name"], schema_version=mapping["schema_version"],
        projection_version=mapping["projection_version"], owner=mapping["owner"],
        authorities=tuple(_reference(item) for item in mapping["authorities"]),
    )


def _safe_path(root: Path, relative: str) -> Path | None:
    if (not relative or "\\" in relative or Path(relative).is_absolute() or
            re.match(r"^[A-Za-z]:", relative) or relative.startswith("//") or
            any(part in {"", ".", ".."} for part in relative.split("/"))):
        return None
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    return candidate


def _normal_heading(value: str) -> str:
    return " ".join(unicodedata.normalize("NFC", value).strip().split())


def _headings(markdown: str) -> tuple[str, ...]:
    document = separate_front_matter(markdown)
    found: list[str] = []
    fence: str | None = None
    for line in document.markdown_body.splitlines():
        stripped = line.lstrip()
        marker = "```" if stripped.startswith("```") else "~~~" if stripped.startswith("~~~") else None
        if marker:
            fence = None if fence == marker else marker if fence is None else fence
            continue
        if fence is not None:
            continue
        match = re.fullmatch(r"#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*", line)
        if match:
            found.append(_normal_heading(match.group(1)))
    return tuple(found)


def _authority_diagnostics(root: Path, reference: ProjectionReference) -> list[ConfigurationDiagnostic]:
    relative = reference.path
    path = _safe_path(root, relative)
    remediation = "Restore the exact cited authority or update the projection through approved governance."
    if path is None or not path.is_file():
        return [ConfigurationDiagnostic("VAL-CTX-004", "A cited authority is unavailable.", authority=reference, remediation=remediation)]
    try:
        text = path.read_text(encoding="utf-8").lstrip("\ufeff")
    except (OSError, UnicodeError):
        return [ConfigurationDiagnostic("VAL-CTX-004", "A cited authority is unavailable.", authority=reference, remediation=remediation)]
    diagnostics: list[ConfigurationDiagnostic] = []
    document = separate_front_matter(text)
    metadata: Mapping[str, Any] = {}
    if document.front_matter_text is not None:
        try:
            metadata = safe_load_mapping(document.front_matter_text)
        except ParsingError:
            diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Authority metadata is structurally unusable.", authority=reference))
            return diagnostics
    if reference.governing_id is not None and metadata.get("id") != reference.governing_id:
        diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Authority identifier does not match the projection.", authority=reference))
    if reference.expected_version is not None and metadata.get("version") != reference.expected_version:
        diagnostics.append(ConfigurationDiagnostic("VAL-CTX-003", "Authority version does not match the projection.", authority=reference))
    if reference.owner is not None and metadata.get("owner") != reference.owner:
        diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Authority owner does not match the projection.", authority=reference))
    if reference.reference_type == "policy-authority" and reference.governing_id and reference.path.startswith("docs/architecture/") and metadata.get("status") != "draft":
        diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Direct Architecture authority lifecycle is not draft.", authority=reference))
    if reference.section is not None:
        count = _headings(text).count(_normal_heading(reference.section))
        if count == 0:
            diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Cited authority section is missing.", authority=reference))
        elif count > 1:
            diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Cited authority section is ambiguous.", authority=reference))
    return diagnostics


def _load_schema(root: Path, relative: str) -> Mapping[str, Any]:
    path = _safe_path(root, relative)
    if path is None:
        raise RegistryLoadError("Schema path is outside the repository context.")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise RegistryLoadError("Registry schema is malformed or unreadable.") from exc
    if not isinstance(value, dict):
        raise RegistryLoadError("Registry schema root is invalid.")
    return value


def _construct(name: str, mapping: Mapping[str, Any]) -> object:
    envelope = _envelope(mapping)
    if name == "rules":
        return RulesProjection(envelope, tuple(RuleDefinition(
            rule_id=item["rule_id"], title=item["title"], classification=item["classification"],
            layer=item["layer"], severity=item["severity"],
            authority=tuple(_reference(ref) for ref in item["authority"]),
            remediation=item["remediation"], package_2a_treatment=item["package_2a_treatment"],
            release_status=item["release_status"],
        ) for item in mapping["rules"]))
    if name == "controlled-values":
        make_values = lambda key: tuple(ControlledValue(**item) for item in mapping[key])
        return ControlledValuesProjection(envelope, tuple(mapping["core_field_order"]), mapping["semantic_version_pattern"], make_values("object_types"), make_values("lifecycles"))
    if name == "artifact-families":
        family = mapping["families"][0]
        return ArtifactFamilyProjection(envelope, family["family_id"], family["owner"], family["scope_mode"], tuple(FamilyScopeArtifact(**item) for item in family["artifacts"]), tuple(family["excluded_paths"]))
    entries = []
    for item in mapping["compatibility_entries"]:
        legacy = tuple(item["legacy_form"]) if isinstance(item["legacy_form"], list) else item["legacy_form"]
        canonical = tuple(item["canonical_treatment"]) if isinstance(item["canonical_treatment"], list) else item["canonical_treatment"]
        entries.append(CompatibilityEntry(
            entry_id=item["entry_id"], kind=item["kind"], evidence_path=item["evidence_path"],
            scope_paths=tuple(item["scope_paths"]), legacy_form=legacy, canonical_treatment=canonical,
            policy_authority=_reference(item["policy_authority"]), rule_id=item["rule_id"],
            severity=item["severity"], repository_compatible=item["repository-compatible"],
            repository_validated=item["repository-validated"],
            owner=item["owner"], removal_authority=item["removal_authority"],
            exit_criteria_section=item["exit_criteria_section"],
        ))
    return CompatibilityProjection(envelope, tuple(entries))


def validate_projection_set(repository_root: Path) -> ProjectionLoadResult:
    """Validate the exact Package 2A set and return safe deterministic diagnostics."""

    root = repository_root.resolve()
    diagnostics: list[ConfigurationDiagnostic] = []
    mappings: dict[str, Mapping[str, Any]] = {}
    envelope_schema: Mapping[str, Any]
    try:
        envelope_schema = _load_schema(root, ENVELOPE_SCHEMA_PATH)
    except RegistryLoadError:
        return ProjectionLoadResult(None, (ConfigurationDiagnostic("VAL-CFG-001", "Projection envelope schema is unusable."),))
    for name in sorted(REGISTRY_PATHS):
        relative = REGISTRY_PATHS[name]
        path = _safe_path(root, relative)
        if path is None or not path.is_file():
            diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Required projection is unavailable.", relative))
            continue
        try:
            mapping = read_registry_mapping(path)
            schema = _load_schema(root, SCHEMA_PATHS[name])
            issues = validate_schema(mapping, envelope_schema) + validate_schema(mapping, schema)
        except (RegistryLoadError, UnsupportedSchemaError):
            diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", "Projection or schema configuration is malformed.", relative))
            continue
        for issue in issues:
            diagnostics.append(ConfigurationDiagnostic("VAL-CFG-001", issue.message, relative, issue.path, issue.keyword, remediation="Correct the governed projection or schema and rerun projection validation."))
        if not issues:
            mappings[name] = mapping
            for authority in _envelope(mapping).authorities:
                diagnostics.extend(_authority_diagnostics(root, authority))
    if diagnostics or len(mappings) != 4:
        return ProjectionLoadResult(None, tuple(sorted(diagnostics, key=ConfigurationDiagnostic.sort_key)))
    projections = {name: _construct(name, mapping) for name, mapping in mappings.items()}
    rules = projections["rules"]
    controlled = projections["controlled-values"]
    family = projections["artifact-families"]
    compatibility = projections["compatibility"]
    assert isinstance(rules, RulesProjection)
    assert isinstance(controlled, ControlledValuesProjection)
    assert isinstance(family, ArtifactFamilyProjection)
    assert isinstance(compatibility, CompatibilityProjection)
    semantic: list[ConfigurationDiagnostic] = []
    rule_envelope = {
        key: value for key, value in mappings["rules"].items() if key != "rules"
    }
    explicit_contracts = (
        (rule_envelope, EXPECTED_RULE_ENVELOPE, REGISTRY_PATHS["rules"]),
        (tuple(mappings["rules"]["rules"]), EXPECTED_RULES, REGISTRY_PATHS["rules"]),
        (mappings["controlled-values"], EXPECTED_CONTROLLED_VALUES, REGISTRY_PATHS["controlled-values"]),
        (mappings["artifact-families"], EXPECTED_ARTIFACT_FAMILIES, REGISTRY_PATHS["artifact-families"]),
        (mappings["compatibility"], EXPECTED_COMPATIBILITY, REGISTRY_PATHS["compatibility"]),
    )
    for actual, expected, relative in explicit_contracts:
        if actual != expected:
            semantic.append(ConfigurationDiagnostic(
                "VAL-CFG-001",
                "Projection content differs from the approved explicit semantic contract.",
                relative,
            ))
    ids = tuple(rule.rule_id for rule in rules.rules)
    if ids != tuple(sorted(ids)) or len(ids) != len(set(ids)) or set(ids) != RELEASED_RULE_IDS:
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Released rule catalog is incomplete, unordered, duplicated, or contains a reserved rule.", REGISTRY_PATHS["rules"]))
    if tuple(value.value for value in controlled.object_types) != tuple(sorted(value.value for value in controlled.object_types)):
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Object types are not deterministically ordered.", REGISTRY_PATHS["controlled-values"]))
    if tuple(value.value for value in controlled.lifecycles) != tuple(sorted(value.value for value in controlled.lifecycles)):
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Lifecycles are not deterministically ordered.", REGISTRY_PATHS["controlled-values"]))
    if tuple(value.value for value in controlled.object_types) != OBJECT_TYPES or tuple(value.value for value in controlled.lifecycles) != LIFECYCLES or controlled.core_field_order != ("title", "id", "object_type", "status") or controlled.semantic_version_pattern != r"^[0-9]+\.[0-9]+\.[0-9]+$":
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Controlled values differ from the approved exact projection.", REGISTRY_PATHS["controlled-values"]))
    paths = tuple(item.path for item in family.artifacts)
    classifications = tuple(item.classification for item in family.artifacts)
    if paths != ARCHITECTURE_PATHS or classifications != FAMILY_CLASSIFICATIONS or family.excluded_paths != ("docs/architecture/repository-metadata-standard.md",):
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Architecture scope differs from the approved exact boundary.", REGISTRY_PATHS["artifact-families"]))
    entry_ids = tuple(item.entry_id for item in compatibility.entries)
    refs = tuple(item.rule_id for item in compatibility.entries)
    forms = tuple((item.kind, item.legacy_form, item.canonical_treatment, item.policy_authority.section) for item in compatibility.entries)
    if entry_ids != tuple(sorted(entry_ids)) or refs != COMPATIBILITY_RULES or forms != COMPATIBILITY_FORMS or any(item.evidence_path != "docs/architecture/09-readme-navigation-standard.md" or item.scope_paths != ("docs/architecture/09-readme-navigation-standard.md",) or item.severity != "WARNING" or item.repository_compatible != "permitted" or item.repository_validated != "not permitted" for item in compatibility.entries):
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Compatibility entries differ from the approved exact boundary.", REGISTRY_PATHS["compatibility"]))
    if "VAL-COMPAT-002" in refs or any(rule_id not in RELEASED_RULE_IDS for rule_id in refs):
        semantic.append(ConfigurationDiagnostic("VAL-CFG-001", "Compatibility registry contains an invalid rule reference.", REGISTRY_PATHS["compatibility"]))
    for rule in rules.rules:
        for authority in rule.authority:
            semantic.extend(_authority_diagnostics(root, authority))
    for entry in compatibility.entries:
        semantic.extend(_authority_diagnostics(root, entry.policy_authority))
    for artifact in family.artifacts:
        reference_type = "policy-authority" if artifact.classification == "policy-authority" else "compatibility-evidence" if artifact.classification == "compatibility-evidence" else "scope-evidence"
        semantic.extend(_authority_diagnostics(root, ProjectionReference(
            path=artifact.path, reference_type=reference_type,
            governing_id=artifact.authority_id,
            expected_version=artifact.expected_version,
            owner="Repository Architecture" if artifact.classification == "policy-authority" else None,
        )))
    if semantic:
        return ProjectionLoadResult(None, tuple(sorted(semantic, key=ConfigurationDiagnostic.sort_key)))
    return ProjectionLoadResult(ProjectionSet(rules, controlled, family, compatibility))


def load_projection_set(repository_root: Path) -> ProjectionSet:
    """Load the complete set or raise one safe configuration exception."""

    result = validate_projection_set(repository_root)
    if not result.valid:
        raise RegistryLoadError("Package 2A projection set is invalid.")
    assert result.projection_set is not None
    return result.projection_set
