---
id: RN-20261213-161526-security-early-risk-triage
type: raw_note
created_at: '2026-12-13T16:15:26+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-02
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Select specialist involvement from risk and evidence

13 December 2026 · supplied Security walkthrough · Scene 02

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 02. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 02　企画段階で、どこに専門家が入るかを決める

POは直接連絡する案A、既存の通知を使う案B、予約と点検を自動連携する案Cを比較中。AIはSecurity Failure Modelをたどり、各案がどの条件に依存するかを報告する。

| 案 | 最初のリスク仮説 | 次の行動 |
|---|---|---|
| A　担当者が直接連絡 | 交代時に電話での判断が引き継がれない可能性 | 現場責任者に引き継ぎの記録と担当を確認する |
| B　既存サービスで通知 | 通知した相手と、引き渡す時点の担当者が異なる可能性 | Securityが設計に参加し、交代・訂正時の判断を確認する |
| C　台帳同士を自動連携 | 電話の取り置きが記録に含まれず、自動判定の根拠が不足する | EAとPOに情報の不足を返し、自動化の範囲を見直す |

ここでは影響の大きさと証拠の確かさを別々に扱う。重大な影響が想定され、判断材料が乏しい案は早めに人間へ戻す。低リスクとされた案件も一部を人間が抽出確認する。

以降は他の3編と同じく、Aを試した結果、連絡負荷が残り、Bの試作に進んだとする。
