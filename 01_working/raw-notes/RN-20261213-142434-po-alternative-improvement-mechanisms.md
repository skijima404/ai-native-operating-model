---
id: RN-20261213-142434-po-alternative-improvement-mechanisms
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-04
tags:
- architecture
- discovery
relations:
- type: references
  target: RN-20261213-140220-value-hypothesis-stress-test
---
# Compare operational and software improvements

13 December 2026 · imported fictional PO walkthrough · section 04

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 04. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 04　改善機会を選び、Future Stateを複数描く

POがAIに渡す問いは「点検が終わった後、どうすれば次に使える人へ早く渡せるか」。現場と一緒に、仕組みの違う案を並べる。

| 案 | 変わる仕事 | 何がわかれば採用できるか |
|---|---|---|
| A　点検担当者が直接連絡する | 台帳更新を待たず、取り置きを確認して電話する | 担当者の負担や連絡漏れが許容範囲か |
| B　既存の通知機能を使う | 貸出可能と確認した人が待機者へ通知する | 必要な相手だけに届き、変更を取り消せるか |
| C　予約と点検の記録を連携する | システムが候補を示し、例外だけ担当者が判断する | 電話での取り置きを含め、判断に必要な状態が揃うか |

POと並行して、EAはアプリケーションポートフォリオとデータカタログを調べる。AIが類似機能を見つけたら、担当者と利用条件までたどる。Securityは部署をまたぐ通知に必要な情報を確認する。

まずAを一拠点で試す。これで目標を満たし、現場の負荷も許容できれば、運用変更だけで終了できる。連絡負荷が残ればBを試す。Cへの投資は、既存の手段で解けなかった問題を説明できるまで保留する。
