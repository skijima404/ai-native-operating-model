---
id: RN-20261213-155429-pe-investigability-across-boundaries
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-07
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Trace evidence across product and platform boundaries

13 December 2026 · imported PE walkthrough · Scene 07

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 07. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 07　夜勤の26分を、どこまで説明できるか

試行後、POから結果が届いた。連絡までの中央値は35分から7分、引き渡しまでの中央値は45分から18分。一方、夜勤の緊急依頼から受け取りまでの90パーセンタイルは15分から26分に延びた。POは全体展開の保留を提案する。

> 「通知サービスでは、受け付けてから数秒で配信できています」\
> 「では、緊急依頼を受けてから、通知サービスに届くまでは？」

Platform TeamとSREは一件ずつ時刻をそろえ、下の区間をたどる。全体の90パーセンタイルの差を、特定の一件で生じた11分の遅延とは扱わない。

| 区間 | 証拠を持つ人・仕組み | 欠けていたら何が言えないか |
|---|---|---|
| 電話受付 → 取り置き判断 | 夜勤担当者と業務記録 | 担当者が気づくまでの時間 |
| 判断 → 通知依頼 | 業務アプリの判断記録と送信履歴 | 判断後にアプリ内で待った時間 |
| 通知受付 → 配信 | 通知サービスの処理履歴 | 配信経路での滞留 |
| 配信 → 受取確認 → 機材引き渡し | 利用者の確認記録、貸出票、聞き取り | 人が気づいた時刻と、実際に機材を受け取った時刻 |

AIはCatalog、構成履歴、稼働バージョンから調査先を絞り、同じ案件と時間帯の証拠を集める。電話受付の時刻がなければ、そこは「不明」とする。担当者と計測方法を決め、次の試行で記録する。

**Investigabilityの検証**　設計に参加していない当番担当者に一件を渡す。どこまで事実を確認でき、何が未立証で、次に誰へ何を聞けばよいか説明できるだろうか。答えられなかった区間が、次の改善候補になる。
