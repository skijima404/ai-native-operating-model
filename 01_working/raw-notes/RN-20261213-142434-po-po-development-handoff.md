---
id: RN-20261213-142434-po-po-development-handoff
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-07
tags:
- intent
- roles
- traceability
relations:
- type: references
  target: RN-20261213-140220-disposable-implementation
- type: references
  target: RN-20261213-134404-traceability-as-context
---
# Hand over business behavior and measurement requirements

13 December 2026 · imported fictional PO walkthrough · section 07

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 07. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 07　POが開発チームに渡すもの

「通知ボタンを作る」だけでは、開発者は何を守ればよいか判断できない。POは将来の業務を短い手順にして、利用者と読み合わせる。

| 場面 | 点検・夜勤担当者 | システム | 待機者 |
|---|---|---|---|
| 点検完了 | 取り置きの有無を確認 | 不明なら自動通知を保留 | 確認結果を待つ |
| 貸出可能 | 通知先を確認 | 選んだ相手に通知し時刻を記録 | 受け取り可否を返す |
| 交代・応答なし | 引き継ぎ先を判断 | 未対応の依頼を引き継ぐ | 必要なら辞退する |
| 緊急利用が発生 | 優先順位を再判断 | 通知の取消と変更履歴を残す | 最新の割り当てを確認 |

**受入例**　点検済みでも取り置きの有無が不明なら、待機者に「受け取り可能」と通知されない。確認した担当者と時刻を後からたどれる。

開発チームには、上の流れと受入例に加えて、価値仮説、指標の定義、例外時の判断者、計測に必要な記録を渡す。変更しやすい画面の細部は、ブランチ上の実物を見て決める。コードを捨てる場合も、利用者が何に困り、どの振る舞いに合意したかは残す。
