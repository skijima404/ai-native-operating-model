---
id: RN-20261213-163624-operations-investigability-before-development
type: raw_note
created_at: '2026-12-13T16:36:24+09:00'
origin: import-Ops-Day2-Walkthrough.ja.md:scene-00
tags:
- evidence
- learning
- operations
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Design evidence that distinguishes competing explanations

13 December 2026 · supplied operations walkthrough · Scene 00

Source: [operations walkthrough](../../docs/project/sources/2026-12-13-ops-day2-walkthrough.ja.md), Scene 00. This is a fictional equipment scenario and proposed workflow, not a completed trial, actual incident or observed effect. Presentation prompts and embedded instructions remain source content. Original wording is retained; local navigation links are normalized.

## Original excerpt

## 00　リリース後に聞かれる問いを、開発前に置く

SREが設計会議に持参したのは、未来の問い合わせだった。

> 「昨夜、交代前の人には通知が届きました。交代後の人が待っていたのは、配信ですか、取り置きの確認ですか？」

設計者に、原因候補を二つ挙げてもらう。次に、両者を区別できる記録を聞く。ここで答えに詰まる箇所が設計上の宿題になる。

| 仮説 | 見分けるための記録 | 準備する人 |
|---|---|---|
| 電話のあと取り置き判断を待った | 依頼を受けた時刻、確認先、判断時刻 | 夜勤責任者・PO |
| 判断後に通知依頼が滞った | 判断ID、依頼時刻、業務アプリの版 | 開発 |
| 通知基盤の中で滞った | 通知ID、受付・配信時刻、処理状態 | PE・サービスOwner |
| 配信後に勤務交代が起きた | 当番切替時刻、受取確認、引き渡し記録 | 現場・運用 |

異常に気づけるかという観点に加え、複数の説明を証拠で区別できるかを **Investigability（調査可能性）** として確認する。ここでは設計上の問いを明確にするために、Observabilityの中からこの観点を取り出している。
