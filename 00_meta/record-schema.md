# Record schema

Use [templates](../templates/README.md) and [relations](relation-schema.md).
Raw Notes keep the existing id, type, created_at, origin, tags and relations.
Analysis retains timestamped IDs matching filenames. All records use nonempty
lowercase kebab-case tags and lists of typed relations.

## Analysis

Observation, Hypothesis Episode and Pattern require `knowledge_basis`, a nonempty
list selected only from supported bases:

| Value | Meaning |
| --- | --- |
| recorded_statement | A source records a statement, preference or proposal |
| practitioner_experience | A source explicitly identifies accumulated practice |
| case_recollection | One remembered case without an inspectable primary record |
| external_research | Identifiable external material was actually inspected |
| direct_observation | Actual behavior, event or condition was recorded |
| explicit_validation | A purposeful evidence-gathering activity was completed |
| reasoned_synthesis | Sources were interpreted into a new inference |

Map bases to sources in the body. Experience is not independent validation;
`not_tested` does not mean there is no basis. Do not infer experience from seniority.

Analysis status is `draft`, `proposed`, `rejected`, or `superseded`. It is a
lifecycle, not human review or validation. Analysis never uses `accepted`.
Hypothesis additionally requires `approach`, `result`, and `disposition`, using
the enums in the [promotion policy](promotion-policy.md). A completed result
requires an approach, actual activity, observations and limitations in the body.
Patterns describe applicability and counterexamples in the body.

Artifacts retain status `draft`, `accepted`, `rejected`, or `superseded` and
`scope`, `decision`, `limits`, `revisit`. Storylines use `draft`, `proposed`,
`rejected`, `superseded`; representations use `prototype`, `draft`, `accepted`,
`rejected`, `superseded`. Representation acceptance is not evidence of reader impact.
Rejected/superseded records require `change_reason` and ISO date `changed_at`.
Relation-specific explanations are keyed by target ID in `relation_notes` for
`supports`, `challenges`, `corrects`, and `supersedes`.

No human/AI share, confidence score, review timestamp, or review queue is required.
Missing knowledge must remain explicit; migration must not invent prior activities.

## Validation boundary

Run `python3 scripts/check.py` for metadata, direct relations, cycles, index
freshness and local navigation. Run `python3 -m unittest discover -s tests`
after changing validation rules. Tests are validation-only assets. Source
fidelity, adequacy of evidence and actual adoption authorization still require
reading the relevant source; a passing check does not certify those judgments.
