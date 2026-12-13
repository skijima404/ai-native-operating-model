---
id: RN-20261213-161527-security-evidence-and-judgment-learning
type: raw_note
created_at: '2026-12-13T16:15:27+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-08
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Learn from operational evidence and reassess judgment capability

13 December 2026 · supplied Security walkthrough · Scene 08

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 08. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 08　夜勤の26分をどう読むか

連絡までの中央値は35分から7分、引き渡しまでの中央値は45分から18分。一方、夜勤の緊急依頼から受け取りまでの90パーセンタイルは15分から26分になった。POが全体展開の保留を提案する。

**「追加した確認が遅延の原因だ」と、ここで言えるだろうか。**

SecurityとSREは、電話受付、取り置き判断、通知訂正、当番への確認、引き渡しを案件ごとに追う。勤務交代の有無、繁忙度、機材の種類も確認する。集計値の差だけで個別の原因は特定できない。

| 調査でわかった場合 | 次に動く人 | 知識への還流 |
|---|---|---|
| 確認先の判断に迷っていた | 現場責任者・PO | 引き継ぎ手順と判断条件を更新する |
| 交代後の担当者に訂正が届かなかった | 開発・QA・Security | 脅威モデル、受入条件、回帰テストを更新する |
| 通知と元の判断を結び付けられない | PE・SRE | 計装と調査経路を見直し、未立証の原因は保留する |
| 別の業務でも同じ前提を見落とした | Security・EA | 共通の成立条件を検証し、Failure Modelの候補にする |

### セキュリティチーム自身の判断能力も検証する

人間の初稿、AIの指摘、人間が追加した論点、決定と対策、運用実績を関連付ける。AIが低リスクと判定した事例も抽出し、何を見落としたか調べる。対策後に問題が起きなかったという事実だけで、最初の指摘が過剰だったとは判断できない。

数週間後、設計者に「次はAgentが夜勤の引き継ぎを代行します」とだけ伝える。前の受容判断をそのまま流用できない理由を説明し、誰に何を確認すべきかを自力で挙げられるだろうか。

**残したい成果は三つ。** 更新された脅威モデル、Risk Ownerが理解した残存リスク、そして変更の影響に気づける設計者。この三つを次の案件でも確かめる。
