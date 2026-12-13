---
id: RN-20261213-150646-ea-learning-across-initiatives
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-08
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Return evidence to the appropriate knowledge and platform assets

13 December 2026 · supplied EA walkthrough · Scene 08

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 08. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 08　同じ結果を見て、POとEAは別の問いを立てる

PO編の試行結果を、EAも一緒に見る。

| 指標 | 試行前 → 試行後 |
|---|---|
| 連絡までの中央値 | 35分 → 7分 |
| 引き渡しまでの中央値 | 45分 → 18分 |
| 夜勤の緊急依頼から受け取りまでの90パーセンタイル | 15分 → 26分 |
| 連絡作業時間 | 1勤務20分 → 23分 |

POは全拠点への展開を保留するよう提案する。EAは「設計時にどの前提を置いたか。その前提を当時も今も検証できるか」と問い直す。

まず現場とSREが、依頼、取り置き、判断、通知、取消、受け渡しの記録を同じ時間帯・案件で揃える。機材の種類や繁忙度も確認する。26分という結果だけでは原因は確定しない。

| 調査で判明した場合 | 更新先 |
|---|---|
| 電話の依頼時刻が残らず再構成できない | 業務記録と計装。原因は未確定として残す |
| 一つの実装だけで取消が伝わらない | 開発チームの修正と回帰テスト、実装・運用のFailure Knowledge |
| 別案件でも同じ情報の遅れを見落とした | 設計ガイドに確認項目を追加。成功条件への影響を検証し、EA Failure Modelの候補にする |
| 複数チームが同じ追跡処理を自作している | Platform Teamと共通化を検討し、採用後に効果を確認する |

一件の障害から全社標準を増やす前に、どの条件で再発するかを調べる。次の企画で「台帳に現れない判断はありますか？」と聞けるようになれば、今回の経験が別のチームの設計に届いたことになる。
