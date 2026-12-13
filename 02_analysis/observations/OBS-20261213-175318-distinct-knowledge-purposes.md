---
id: OBS-20261213-175318-distinct-knowledge-purposes
type: observation
status: proposed
tags:
- cross-domain
- intent
- learning
knowledge_basis:
- recorded_statement
- practitioner_experience
relations:
- type: derived_from
  target: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
- type: derived_from
  target: RN-20261213-161954-security-review-design-and-shared-vision
- type: references
  target: HYP-20261213-150646-ea-alongside-po
- type: references
  target: HYP-20261213-161527-security-risk-and-judgment-flow
---
# Separate desired architecture, practical guidance and review knowledge

## Scope and knowledge basis

Practitioner experience is the explicitly reported attempt to combine and then separate the Architecture Knowledge Graph and design guide. Recorded statements establish the intended EA and Security knowledge purposes. This is reported experience, not an independently validated comparison.

## Source locations

- [EA knowledge purposes](../../01_working/raw-notes/RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience.md), Design guide: why it was separated and Boundaries.
- [Security knowledge purposes](../../01_working/raw-notes/RN-20261213-161954-security-review-design-and-shared-vision.md), Original wording and Scope.

## What the sources support

The Architecture Knowledge Graph describes the desired future toward Architecture Vision, including Principles. The design guide was separated because actual system design must balance this future against other inputs and constraints. An aspirational direction and practical guidance have different purposes.

The EA Failure Model supplies review perspectives. Implementation/operations failure knowledge captures experience relevant to recurring failure conditions. Security likewise needs review knowledge and design guidance, while its Vision-derived desired-world definition can belong within EA’s Architecture Knowledge Graph.

## Cross-domain boundary

Sharing desired architectural direction does not make specialist review knowledge interchangeable with guidance for creating a design. Nor does it make every implementation incident an architectural principle. These distinctions allow EA, Security and development to use related knowledge for different decisions.

## Limits

Only the Architecture Knowledge Graph and EA Failure Model are explicitly identified as graph implementations in the source. Storage, maintenance responsibilities and interfaces for other collections remain unspecified. Sharing Vision does not transfer all specialist knowledge ownership to EA. Ops prepared Context versus live Evidence is a different distinction and is not inserted into this taxonomy. No universal graph topology or demonstrated effectiveness follows from this extraction.
