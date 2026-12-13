# Relation schema

Relations point from the new record to an existing repository ID, never a path.

| Type | Meaning |
| --- | --- |
| derived_from | Extracted or interpreted from the target |
| adopted_from | Artifact adopts target analysis |
| renders | Representation plays an accepted Artifact |
| references | Context with no evidence implication |
| supports / challenges | Recorded evidence supports/challenges the target |
| corrects | Corrects a precisely stated part of the target |
| supersedes | Replaces the target within a stated scope |
| superseded_by | Points from an old record to its replacement |

Explain evidence, correction scope, or replacement scope in `relation_notes`
keyed by target ID, and elaborate in prose where needed. References and derivation
never automatically imply support. Relations do not inherit transitively.
Derivation/adoption/rendering and replacement chains must be acyclic; inverse
`superseded_by` edges are not included in cycle detection. Replacement links must
be reciprocal, and the old record must be superseded.
Do not add PEK's hierarchy-specific `tests` or Risk Decision relations without
first defining their local use. See [promotion rules](promotion-policy.md).
