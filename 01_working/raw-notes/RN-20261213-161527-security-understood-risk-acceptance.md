---
id: RN-20261213-161527-security-understood-risk-acceptance
type: raw_note
created_at: '2026-12-13T16:15:27+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-05
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Make residual risk and revisit conditions understandable

13 December 2026 · supplied Security walkthrough · Scene 05

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 05. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 05　残るリスクを、引き受ける人の言葉で確認する

追加確認によって誤った引き渡しを減らせても、緊急利用が遅くなる可能性は残る。Securityはこの両面を意思決定者に伝える。

| 役割 | 引き受ける判断 |
|---|---|
| Security | 対策が何を防ぎ、何が残るかを説明し、検証結果を評価する |
| System Architect・開発 | 設計と実装でどの条件を保証できるか、証拠を示す |
| 現場責任者・PO | 確認作業を実際に回せるか、業務への影響を測れるか判断する |
| 権限を持つRisk Owner | 残存リスクを受容するか、追加対策を求めるかを決める |
| 事業責任者 | 受容判断と業務成果の条件を踏まえ、試行や展開の範囲を決める |

### 条件付きで試行する場合の記録例

- **範囲と期限**　夜勤を含む一拠点で2週間。全拠点展開には改めて判断が必要。
- **開始条件**　交代、訂正、確認先が応答しない場合の手順を実演し、電話の依頼時刻から受け取りまで追跡できること。
- **残る懸念**　確認待ちが緊急時の遅延につながる可能性。測定担当は夜勤責任者、結果の確認はPOとSecurity。
- **中断と再判断**　緊急用機材の誤割り当てが1件でもあれば試行を止める。緊急依頼から受け取りまでの90パーセンタイルが15分を超えた場合は全体展開を保留し、再評価する。件数不足も明示する。
- **再レビューの契機**　通知対象の拡大、当番体制の変更、Agentへの判断委譲。

承認前に「どんな変更があれば、今日の判断は使えなくなりますか？」と聞く。受容した本人と後続の設計者が自分の言葉で答えられるかを確かめる。
