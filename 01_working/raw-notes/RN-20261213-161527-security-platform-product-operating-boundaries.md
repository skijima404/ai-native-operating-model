---
id: RN-20261213-161527-security-platform-product-operating-boundaries
type: raw_note
created_at: '2026-12-13T16:15:27+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-06
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Separate shared controls, product decisions and operating procedures

13 December 2026 · supplied Security walkthrough · Scene 06

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 06. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 06　業務の判断と、Platformが強制する制約を分ける

PE編で登場したGolden Pathを、Securityの視点から透かして見る。

| どこで扱うか | このケースでの例 | 何を確認するか |
|---|---|---|
| 共通Platform | 送信主体と委譲範囲の確認、判断IDと通知IDの記録 | 標準UIとAgentのどちらでも、許可範囲を超えた操作を拒否する |
| 機材管理プロダクト | 取り置きの優先順位、現在の利用可否、引き渡し時の再確認 | 入口が変わっても同じ業務条件で判断する |
| 現場運用 | 未記録の電話依頼、当番への照会、緊急時の代替手順 | 確認先が応答しない場面でも次の担当者がわかる |

AIに明確な目的と成功条件を与え、実装手段を選べる余地を残す。重大な操作の制約は実行環境で強制する。人間とAgentで付与する権限に違いがあれば、その違いも明示する。
