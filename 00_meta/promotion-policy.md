# Promotion policy

Adapted from PEK; see [source and adaptation](upstream.md). [Workflow](workflow.md) is the entry point.

## Capture and select

Raw means a source position, not rough prose or human-only authorship. A jointly
written conversation record remains Raw. A retrospective synthesis that adds a
new claim across existing records belongs in Analysis. Do not promote for polish.
Preserve source bodies and IDs; promotion creates a new node, never moves or
removes a source. Corrections identify the exact scope in a new linked note.
Confidentiality overrides preservation: remove sensitive values without repeating
them in corrections or logs. Report committed-history exposure if found.

Look for bounded, recurring, or decision-relevant ideas. Compare existing analysis
before creating the smallest useful set. Defer duplicates, speculative material
without a useful bounded question, and out-of-scope ideas; explain the deferral.
Do not create nodes merely to complete a pipeline.

## Requirements at each boundary

- Cite source IDs through typed [relations](relation-schema.md), with precise source sections or excerpts in the body.
- Separate source statements from interpretation and record ambiguity.
- Record [knowledge basis](record-schema.md), scope and limitations. Neither adoption nor polished prose establishes evidence.
- Inspect the complete composition for identifying details and unsupported claims; source safety does not automatically carry over.
- Run repository checks. These validate structure, not truth or intent alignment.

## Raw Note to Observation

Extract only what the cited source supports. Distinguish a recorded proposal,
preference or fictional example from an observation of actual behavior. Explain
what cannot be concluded. New causal explanations belong in a Hypothesis.

## Observation to Hypothesis Episode

State one assessable claim, learning question, expected signal, and a bounded
scope. Select `experiment`, `research`, `interview`, or `not_selected`.
Record actual activity separately from planned activity. Preserve inspected source
URLs, versions/access dates and relevant findings in a Raw Note, then cite that
record; an external link alone is not a completed research result.

Use `not_tested` if no evidence was gathered. Otherwise use `supports`,
`challenges`, or `inconclusive`; record the actual method, source/participant
selection, observations, limits and residual uncertainty. Simulated participants
are fictional, never interviews. AI summaries are not evidence by themselves.
For research, explain source selection, the exact claim supported, applicability,
and the scope of alternative-source or counterevidence checks. No exhaustive
literature search or universal sample size is required.

Record the next disposition separately: `proceed`, `revise`, `validate_further`,
`stop_for_current_scope`, or `not_decided`. Inconclusive learning may be closed
for the current scope. Proceeding neither proves the claim nor adopts an Artifact.
A new learning attempt creates a new Episode; retain earlier results.

## Episodes to Pattern

Normally cite at least two distinct Episodes. One Episode permits only a proposed
Pattern (or a later rejected/superseded record), labeled single-case interpretation.
Multiple untested Episodes do not establish repeated observed effects. State
applicable contexts, added inference, known counterexamples or that none were
searched for. Never invent cases to qualify a Pattern.

## Analysis to Artifact and playback

Require an explicit, traceable adoption decision, `adopted_from`, scope, limits,
and a revisit trigger. Existing authorization can establish adoption; no extra
confirmation turn is inherently required. A request to draft is not adoption.
Untested ideas and normative choices may be adopted with their basis intact.
For a storyline, also cite the chosen candidate with `derived_from`.
A skipped intermediate layer needs adequate sources and `skip_reason`.
Playback uses `renders` to an accepted Artifact and remains a separate lifecycle.

## Correction, rejection and replacement

Preserve contradictory sources; recency alone does not resolve a conflict.
A correction overrides only its declared scope. Keep rejected and superseded
analysis with a reason and date. Replacements link both `supersedes` and
`superseded_by`; update project status and inspect directly dependent records.
Do not silently rewrite an accepted conclusion through a source correction.

## Review boundaries

Joint drafting needs no authorship accounting or per-node human review gate.
Do not claim that the author reviewed wording or that a check validated its
meaning. Surface consequential contradictions with a focused question while
continuing independent work. Explicit adoption remains separate from drafting.
A lower-reading-cost review approach is [proposed here](review-proposal.md);
it is not a new mandatory approval process.
