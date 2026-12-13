---
id: RN-20261213-150646-ea-risk-led-investigation
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-03
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Select investigations from success conditions and risk hypotheses

13 December 2026 · supplied EA walkthrough · Scene 03

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 03. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 03　EA Failure Modelで、深く調べる箇所を選ぶ

POの価値仮説は「点検後すぐに連絡すれば、緊急利用を妨げずに引き渡しを早められる」。AIには、成功条件を起点に、成立を疑う理由と根拠の不足を挙げてもらう。

| 成功条件 | 懸念 | 今わかること | 次の判断 |
|---|---|---|---|
| 業務成果を実現する | 通常の引き渡しは早くても緊急利用を遅らせる | 夜勤の電話依頼時刻が計測から漏れる | POと現場が基準値を取り直す |
| 稼働初日から運用できる | 勤務交代時の通知集中が連携先の処理能力を超える | 日次件数のみ。ピーク時の余力は不明 | 設計ガイドを使って調査する |

後者は公開Failure Modelの成功条件から原因候補を逆引きできる。

```mermaid
flowchart TD
    A["sc-005 稼働初日の成功"] -->|何が脅かすか| B["rf-003 容量不足"]
    B -->|原因候補| C["rc-012 外部依存の把握漏れ"]
    B -->|原因候補| D["rc-011 現行の処理能力が未分析"]
    B -->|原因候補| E["rc-017 目標構成の容量計画不足"]
```

**まだ容量不足が起きると判定したわけではない。** 影響が大きく、判断材料が不足しているので、EAが直接調査に加わる。AIの一次評価では、影響の大きさと証拠の確かさを別々に示す。
