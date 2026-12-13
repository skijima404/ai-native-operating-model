---
id: RN-20261213-150646-ea-implementation-drift
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-07
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Inspect implementation drift and sample low-risk assessments

13 December 2026 · supplied EA walkthrough · Scene 07

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 07. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 07　週次レビューで、実装が意図を追い越していないか見る

利用者のデモでは、通知がすぐ届いて好評だった。ところがAIが前週との差分を調べると、通知のきっかけが「担当者の貸出可の判断」から「点検完了」に変わっているように見えた。

ここでAIが報告するのは、該当する変更、判断記録との違い、まだ確認できていない点。別の処理で確認が済んでいる可能性もある。実行経路をたどってから人間が判断する。

| 確認結果 | 誰に戻すか |
|---|---|
| 確認処理が抜けた | 開発・QAが実装と受入テストを修正 |
| 電話運用を廃止して前提が変わった | PO・現場・Solution Architectが判断記録を見直す |
| 通知先の変更で受容済みリスクの前提が崩れた | SecurityとRisk Ownerが再評価 |
| 共通Templateの既定動作が誤解を招いた | EAとPlatform Teamが他案件への影響を確認 |

週次は横断レビューの頻度案。重大な制約は変更時や実行時にも強制する。定型案件はAIの報告を精査し、EAの直接参加は高リスク案件に寄せる。低リスク判定も抽出確認して、見落としの偏りを調べる。
