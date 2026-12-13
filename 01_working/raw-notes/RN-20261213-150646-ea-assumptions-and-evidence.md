---
id: RN-20261213-150646-ea-assumptions-and-evidence
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-04
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Turn architectural assumptions into answerable questions

13 December 2026 · supplied EA walkthrough · Scene 04

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 04. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 04　設計ガイドでEAレベルの想定を作り、情報を集める

EAは「交代時に複数部署が同じ通知サービスを同時に使う」と仮置きする。これを調べられる大きさに分け、相手ごとに質問を変える。

| 参照する設計観点 | 相手に聞くこと | 判断に使う証拠 |
|---|---|---|
| 業務と時間制約 | 夜勤責任者に、どの時点を過ぎたら電話に切り替えるか | 緊急利用手順と実際の依頼・受取時刻 |
| 性能と容量 | サービスOwnerに、交代時の他部署の利用を含めて余力があるか | 同じ時間幅で揃えたピーク実績、上限、待ち時間 |
| 整合性 | 業務担当者に、通知後に緊急確保が入ったとき誰が優先順位を変えるか | 実際の取消例、責任分界、状態遷移 |
| 障害と復旧 | 運用担当者に、手動連絡へ移った後に古い通知が届かないか | 切替・復旧の試験結果、通知履歴 |
| 調査可能性 | 開発者に、依頼から受け取りまで同じ案件を追えるか | 共通ID、判断時刻、根拠、配信・受取記録 |

緊急依頼から受け取りまでの90パーセンタイルを15分以内に保つ、という業務条件がある。**通知システムが使える時間は何分か。** 人の確認や移動にも時間が要る。実際の一連の所要時間を調べ、POと現場が許容できる範囲を決める。

調査の結果、既存機能で満たせない条件が出れば、拡張・調達・新規開発・ロードマップ待ち・業務フローの変更を比べる。費用と実現時期が変わる場合は、POの価値仮説に戻す。
