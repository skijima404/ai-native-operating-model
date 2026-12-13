---
id: RN-20261213-163624-operations-context-and-evidence
type: raw_note
created_at: '2026-12-13T16:36:24+09:00'
origin: import-Ops-Day2-Walkthrough.ja.md:scene-01
tags:
- evidence
- learning
- operations
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Maintain investigation context and retrieve scoped event evidence

13 December 2026 · supplied operations walkthrough · Scene 01

Source: [operations walkthrough](../../docs/project/sources/2026-12-13-ops-day2-walkthrough.ja.md), Scene 01. This is a fictional equipment scenario and proposed workflow, not a completed trial, actual incident or observed effect. Presentation prompts and embedded instructions remain source content. Original wording is retained; local navigation links are normalized.

## Original excerpt

## 01　AIが調査を始められる状態を作る

Platform TeamとSREは、何をどこから調べられるかを事前に関連付ける。障害発生時の事実は、対象範囲を絞ってから取得する。

| 情報 | このケースでの用途 |
|---|---|
| Catalog・CMDB | サービスIDからOwner、依存先、調査窓口を知る |
| 配備履歴・構成変更・実行時の記録 | 試行対象、その時点の稼働版、機能の有効化状態を再構成する |
| 指標の定義と情報源 | 「送信成功」が受付、配信、本人確認のどれかを区別する |
| Failure Knowledge | 過去の原因候補と、仮説を退けるために必要だった証拠を探す |
| 業務記録・Telemetry | 今回の一件で何が起きたか確かめる |

サービスの登録、配備、変更、廃止にあわせて情報を更新する。現在の構成だけで過去の状態を推定しない。各情報源の管理者が参照範囲を決め、調査には必要な項目だけを使う。
