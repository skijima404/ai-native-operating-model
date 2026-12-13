---
id: RN-20261213-142434-po-persona-rejection-test
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-06
tags:
- discovery
- learning
- selection
relations:
- type: references
  target: RN-20261213-140220-rejected-option-learning
---
# Allocate user tests to learn about rejected options

13 December 2026 · imported fictional PO walkthrough · section 06

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 06. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 06　人に会える2枠をどこに使うか

Aの試行で連絡負荷が残ったと仮定し、Bの通知方法を複数試作する。AI Personaには日勤の利用者、夜勤の調整担当者などの立場で業務をたどってもらう。

**POが使える実ユーザーテストは2案分。** 今回は推奨案に1枠、AIが見送った案に1枠を使う。

| 案 | AIの予測 | 実際に確かめたい行動 |
|---|---|---|
| 待機者本人だけに通知 | 通知が少なく、対応しやすい | 交代後も受け取り手が見つかるか |
| 引き継ぎ先にも通知 | 通知が煩わしく、無視される | 夜勤の担当交代で連絡が途切れずに済むか |

見送り案が役立てば、Personaが勤務交代という条件を見落とした可能性がある。逆に推奨案で引き継ぎが途切れれば、過大評価を疑う。予測と観察を別々に保存し、次のテストで確かめる。2案だけから全体の誤判定率は推定できない。
