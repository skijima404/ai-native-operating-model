---
id: RN-20261213-143922-persona-revision-feedback-loop
type: raw_note
created_at: '2026-12-13T14:39:22+09:00'
origin: conversation
tags:
- discovery
- learning
- selection
relations:
- type: references
  target: RN-20261213-143746-repository-to-human-test-flow
- type: references
  target: RN-20261213-114954-discovery
- type: references
  target: RN-20261213-142434-po-persona-rejection-test
---
# Include persona revision in the discovery process

13 December 2026 · author clarification of the discovery feedback loop

Both human and AI selection can produce false positives and false negatives. The author therefore wants a mechanism for updating personas to be part of the process, rather than treating persona-based filtering as fixed. The update method has not yet been selected.

## Original wording

> そうなんですよ。どうやったって人間もAIもFalse-positiveやFalse-negativeを出します。
> なんらかの方法でペルソナの更新が必要になるので、それもプロセスに組み込む必要がありますね

## Connection to the preceding proposal

This clarification extends the repository-to-human-test flow: persona-based selection needs a feedback path for revision. Existing discovery notes propose retaining predictions separately from human observations, testing some rejected options, preserving earlier persona versions and checking revised hypotheses on later cases. Those proposals provide candidate mechanisms; this clarification does not select a particular sampling rate, update algorithm or acceptance threshold.

## Limits

No measured false-positive or false-negative rates, completed persona updates or observed improvements were reported. A human test is evidence from a particular context, not an infallible label of an idea’s value. A discrepancy alone does not establish that the persona caused it. The exact positive criterion, update conditions and evaluation method remain open. This records a process requirement at working-note level, not an adopted Artifact.
