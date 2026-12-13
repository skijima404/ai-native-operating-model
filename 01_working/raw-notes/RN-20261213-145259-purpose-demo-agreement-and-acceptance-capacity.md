---
id: RN-20261213-145259-purpose-demo-agreement-and-acceptance-capacity
type: raw_note
created_at: '2026-12-13T14:52:59+09:00'
origin: conversation
tags:
- discovery
- intent
- judgment
- learning
- selection
relations:
- type: references
  target: RN-20261213-143746-repository-to-human-test-flow
- type: references
  target: RN-20261213-140220-disposable-implementation
- type: references
  target: RN-20261213-142434-po-po-development-handoff
- type: references
  target: RN-20261213-143131-walkthrough-change-and-bottlenecks
---
# Shift PO attention toward purpose and agreement through working software

13 December 2026 · author walkthrough continuation · connected design proposal

## Proposed change and its consequences

The author sees coding as already operating at AI speed and expects careful articulation of why to build to contribute more to outcomes than exhaustively specifying what to build in advance. This is the author’s assessment and expected effect, not a measured comparison reported here.

Business agreement remains a constraint. In the author’s view, text-based agreement is inefficient for unfamiliar AI-enabled solutions because people cannot meaningfully assess what they have neither seen nor imagined. The proposed basis for agreement is a prototype, or possibly a provisional high-level operating manual describing future work.

Rapid implementation creates a further possibility: building an initial implementation and showing it in a subsequent demo could be more efficient than making a separate prototype first. This remains a possibility rather than a selected universal workflow. Extensive scrapping and rebuilding could make the code difficult to maintain. The author also anticipates that rapid feature production shifts the constraint toward demo capacity and users’ capacity to accept changes.

Keep this chain together: faster coding → greater attention to purpose → agreement through a concrete experience → possible convergence of prototype and implementation → rebuilding/maintainability concerns and constrained demo/user acceptance capacity.

## Original wording

> すでにコーディングがAIのスピードになっているので、何を作るかを丁寧に詰めるよりは、なぜ作るかを丁寧に作るほうがOutcomeに貢献すると思っている
>
> ビジネス側との合意形成が問題。ドキュメントはもう役に立たず、AIを使ったソリューションであれば尚更もう文字を使った合意形成はEfficientではない。なぜなら人は見たことも想像もできないものに対してはなんとも言えないから。
>
> だから合意形成はプロトタイピングをしたものに対して合意することになるでしょう
>
> あるいはハイレベルの、でも仮の業務マニュアルか。
>
> でもそうなると2つ問題があって
> - 下手するとプロトタイピングの前に実際に作って、事後のデモで見せちゃった方が効率的なんだよなあ
>   - このばあいは、スクラップ & ビルドを派手にやるから、コードが汚くなることが問題かも
>   - 何れにしても合意形成はドキュメントではなくなる
> - もう一つ、機能をガンガン作れるとすると、今度はデモやユーザーの受け入れ側にボトルネックが来る

## Scope and unresolved distinctions

The proposal concerns how stakeholders form agreement about unfamiliar behavior. It does not establish a policy to remove durable intent, acceptance criteria or decision records. The simultaneous mention of a provisional operating manual remains explicit: text-only description and a concrete description of future work are not yet given a precise boundary. No additional definition is imposed by this capture.

An implementation used for demonstration is not automatically approved for production. No change to production reuse or validation rules is adopted. Code degradation from rebuilding is a concern, not an observed outcome in this discussion. Demo throughput and user acceptance capacity are prospective constraints; no rates or measurements are supplied. The meaning of user acceptance can be refined later without blocking capture.

The author explicitly stops the current exploration here. Whether future applications need a UI is a possible future question, not a new direction to elaborate now. No claim that UI will disappear is made.

> まずここまで。
>
> 将来のアプリケーションがUIが必要かとか色々ありますけども、あまりここから発展させなくてもいいかなあと。
>
> (raw-noteには残すでしょうが。)
