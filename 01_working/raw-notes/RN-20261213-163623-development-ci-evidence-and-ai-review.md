---
id: RN-20261213-163623-development-ci-evidence-and-ai-review
type: raw_note
created_at: '2026-12-13T16:36:23+09:00'
origin: import-Development-CICD-Walkthrough.ja.md:scene-03
tags:
- delivery
- intent
- learning
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Combine reproducible CI checks with AI review findings

13 December 2026 · supplied development walkthrough · Scene 03

Source: [development walkthrough](../../docs/project/sources/2026-12-13-development-cicd-walkthrough.ja.md), Scene 03. This is a fictional equipment scenario and proposed workflow, not a completed trial, actual incident or observed effect. Presentation prompts and embedded instructions remain source content. Original wording is retained; local navigation links are normalized.

## Original excerpt

## 03　人が見ていない間にCIが確認すること

| シナリオ | 期待する振る舞い | 残す証拠 |
|---|---|---|
| 点検済み、取り置きは未確認 | 通知を保留する | 判断状態と送信件数 |
| 通知後に緊急確保 | 古い案内だけでは引き渡せない | 元の判断と変更後の判断の対応 |
| 勤務交代 | 現担当者が最新状態を確認できる | 架空の勤務表と確認結果 |
| 通知の再試行 | 同じ依頼で二重に割り当てない | 依頼IDごとの結果 |
| 手動運用から復帰 | 古い通知を無条件に再送しない | 保留中の依頼を照合した記録 |

開発・QAが期待値を合意し、CIは再現可能な項目を判定する。AIは変更範囲を設計判断、脅威モデル、過去の不具合と照合し、追加で確かめたい点を根拠付きで報告する。必須条件の失敗をAIの低リスク評価で上書きしない。
