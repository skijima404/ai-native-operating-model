---
id: RN-20261213-143746-repository-to-human-test-flow
type: raw_note
created_at: '2026-12-13T14:37:46+09:00'
origin: conversation
tags:
- context-engineering
- discovery
- knowledge
- learning
- selection
relations:
- type: references
  target: RN-20261213-114954-discovery
- type: references
  target: RN-20261213-142434-po-persona-rejection-test
- type: references
  target: RN-20261213-143131-walkthrough-change-and-bottlenecks
---
# Recover overlooked ideas and filter experiments before scarce human tests

13 December 2026 · author clarification of the connected discovery flow

## Connected proposal

The PO captures fragmentary thinking in a repository using a mechanism like this project’s Raw Notes. AI revisits those records to recover ideas or concerns the PO may have unintentionally overlooked. AI involvement increases the candidate pool, creating a need for filtering. AI Persona Tests help narrow the candidates before Human User Tests.

The author expects human-test capacity to increase little because coordination and other human effort do not change much in this scenario. More ideas can nevertheless pass through experiments before that boundary. The hoped-for effect is a better chance of retaining strong ideas, with human bias made more visible and open to comparison.

This is one connected source proposal. Preserve the relation between repository capture, retrieval, candidate expansion, experiments, filtering and scarce human validation rather than treating each as an independent tip. The author reports that the broader flow was already explored with ChatGPT; that earlier conversation was not supplied or independently inspected here.

## Original wording

> 今回のraw-noteの仕組みのようなものを使って、断片的な思考からPOが無意識的に取りこぼしたものなどをRepoからAIが拾ってくれる
>
> 結果的にAIの関与でアイデアが増えるため、フィルターする必要が出てくる
>
> AI Persona Testを使って絞り込み
>
> 最終的なHuman User Testで実際に試せる数は、人間のCoordinationなどのEffortは変わらないからあまり増えない
>
> ただしより多いアイデアをExperimentsにかけられるから、優秀なアイデアを残しやすくなるのでは
>
> (この方法なら人間のバイアスも相対化できるでしょうし)

## Epistemic boundary

The source proposes a workflow and expected effects; it reports no executed comparison or measured selection improvement. AI Persona Tests are simulations, not observations of real users. Increased experiment volume does not establish better selection. The claim about coordination effort is a scenario assumption, not a universal limit on human-test capacity. Bias relativization is an expectation, not a claim that AI is unbiased.

The earlier rejected-option sampling proposal is relevant context for examining the filter. It does not establish that this expanded candidate pool will retain better ideas. No new Pattern or Artifact is adopted here.
