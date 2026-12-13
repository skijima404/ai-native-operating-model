---
id: RN-20261213-163624-operations-recovery-and-causal-validation
type: raw_note
created_at: '2026-12-13T16:36:24+09:00'
origin: import-Ops-Day2-Walkthrough.ja.md:scene-05
tags:
- evidence
- learning
- operations
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Separate recovery from causal validation and rollout judgment

13 December 2026 · supplied operations walkthrough · Scene 05

Source: [operations walkthrough](../../docs/project/sources/2026-12-13-ops-day2-walkthrough.ja.md), Scene 05. This is a fictional equipment scenario and proposed workflow, not a completed trial, actual incident or observed effect. Presentation prompts and embedded instructions remain source content. Original wording is retained; local navigation links are normalized.

## Original excerpt

## 05　復旧と原因の検証を別々に進める

| 判断が必要な場面 | 自動化しておくこと | 人間が判断すること |
|---|---|---|
| 試行の中断条件を検知 | 対象の絞り込み、当番への通知、関連記録の保全 | 現場責任者が中断手順を指揮し、リスクの変化を共有する |
| 手動連絡へ切り替える | 未完了の依頼と送信済み通知の一覧を準備 | 現場が優先順位と連絡先を再確認する |
| サービスを再開する | 旧版・現行版の処理状態を照合し差分を示す | 当番と現場が未処理分の扱い、再開の可否を決める |
| 全体展開を再検討する | 対象別の実績、欠測、対策後の変化を集計 | PO・事業責任者が判断し、受容条件が変わればRisk Ownerへ戻す |

サービスが再開できても原因が未確定なことはある。復旧の時刻、業務が通常に戻った時刻、原因を裏付けた時点を別々に残す。
