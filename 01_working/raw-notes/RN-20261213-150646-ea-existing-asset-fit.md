---
id: RN-20261213-150646-ea-existing-asset-fit
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-02
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Check the conditions of existing asset reuse

13 December 2026 · supplied EA walkthrough · Scene 02

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 02. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 02　「それ、もうありますよ」の先まで調べる

POがFuture Stateを検討する間に、AIがApplication Portfolio、Data Catalog、Service Catalogを検索する。EAは候補のOwnerに、今も使えるか、どの条件で使えるかを確認する。

| POの案 | AIが見つけた候補 | EAが確かめること |
|---|---|---|
| A　点検担当者が直接連絡 | 既存の勤務交代表と連絡手順 | 運用変更だけで試せるか。連絡負荷は誰に移るか |
| B　既存機能で通知 | 他部署が使う通知サービス | 引き継ぎ先の識別、取消、履歴、利用条件、廃止予定 |
| C　予約と点検を連携 | 機材IDを持つ二つの台帳と予約API | IDの対応、更新の意味、取り置きの記録、接続上限 |

AIが返した「該当なし」は検索範囲での結果として扱う。登録漏れや更新日の古い候補は、担当者に確認する。

**POに返す暫定判断**　Aは一拠点ですぐ試せる。Bは通知の配送を再利用できそうだが、貸出可否を決める手順が要る。Cは二つの台帳をつないでも電話の取り置きが残る。今の不足は、緊急確保を勤務交代後も共有する能力にある。

Aだけで目標に届けば、開発はここで終えられる。以降はPO編と同様、Aで担当者の連絡負荷が残り、Bを試す場合を追う。
