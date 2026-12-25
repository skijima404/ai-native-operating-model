---
id: OBS-20261216-134124-review-procedure-knowledge-and-context
type: observation
status: proposed
tags:
- knowledge
- security
- architecture
knowledge_basis:
- recorded_statement
relations:
- type: derived_from
  target: RN-20261214-000928-skills-band-and-separate-failure-models
- type: derived_from
  target: RN-20261214-001400-attack-case-catalog-separate-from-skills
- type: derived_from
  target: RN-20261214-001508-threat-modeling-assistant-composition
- type: references
  target: OBS-20261213-175318-distinct-knowledge-purposes
---
# Review procedures, reference knowledge and target context serve distinct roles

## Knowledge basis and source locations

This extracts recorded design clarifications, not observed Assistant behavior. The [Skills-band clarification](../../01_working/raw-notes/RN-20261214-000928-skills-band-and-separate-failure-models.md) distinguishes reusable procedures from failure-model knowledge. The [catalog clarification](../../01_working/raw-notes/RN-20261214-001400-attack-case-catalog-separate-from-skills.md), including the original Japanese wording, explicitly separates attack cases from Skills. The [composition selection](../../01_working/raw-notes/RN-20261214-001508-threat-modeling-assistant-composition.md) combines them in Threat Modeling Assistant applied to target-system context.

## What the sources support

| Element | Intended role |
| --- | --- |
| Review Skills and workflows | Guide how to examine working material, consult knowledge and return grounded questions. |
| Separately maintained Attack Case Catalog | Supply sourced attack cases, applicability conditions and relevant reference knowledge. |
| Target-system context | Provide the design and conditions against which candidate cases are examined. |

Threat Modeling Assistant includes the combination of review Skills and the catalog. The catalog is not merely another name for the procedure. A reference case must be considered against the target conditions; its presence alone does not establish that a threat applies.

EA Failure Model and Security Failure Model retain their distinct review/screening purposes. Specialist threat-model cases remain distinguishable from Security Failure Model screening knowledge. Human design, testing and risk decisions remain with people; reference knowledge and review procedures are also distinct from runtime enforcement.

## Relationship to existing material

The [knowledge-purpose Observation](OBS-20261213-175318-distinct-knowledge-purposes.md) distinguishes desired architecture, practical guidance, review knowledge and experience. This extraction adds detail about the composition of one review capability. The [accepted presentation specification](../../03_artifacts/explanation-and-page-structure.md), ENABLE-07, already describes this composition. This Observation makes the source-backed model distinction independently discoverable without changing that specification or retroactively treating adoption as validation.

## Limits and open questions

No installed Skills, populated catalog, deployed Assistant or measured improvement in threat-model accuracy is established. How procedures and cases are maintained, versioned and evaluated remains local design. The sources do not establish a mandatory architecture for every AI agent or prescribe a physical storage system. Better coverage remains an expectation rather than an observed result.
