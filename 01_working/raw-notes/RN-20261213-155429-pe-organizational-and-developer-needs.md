---
id: RN-20261213-155429-pe-organizational-and-developer-needs
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-00
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Combine developer needs with organizational intent

13 December 2026 · imported PE walkthrough · Scene 00

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 00. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 00　平時から、二つの要求を受け取る

Platform Teamのバックログには、開発チームからの要望と、組織として実現したいアーキテクチャの両方が入ってくる。

| 誰の声か | 持ち込まれた要求 | Platform Teamが検証する問い |
|---|---|---|
| 開発・QA | 通知を試すたびに複数チームに依頼している | どの待ち時間をセルフサービス化で減らせるか |
| EA | 共有資産の利用可否を誰が何に基づいて決めたか、後から追えるようにしたい | 各プロダクトが判断の記録を残す仕組みを共通化できるか |
| Security | 人間とAgentのどちらが操作しても、許された範囲で実行されてほしい | どの操作を実行時に制限し、どこで人間の判断を求めるか |
| SRE | 障害時に担当者と変更履歴を探すだけで時間がかかる | サービス作成時から、何を登録・更新すればよいか |

開発者から明示的な要望がなくても、組織が必要とする機能はある。どれを標準に含めるかは、影響の大きさ、利用頻度、現場の習熟度、維持費から判断する。「みんなが欲しいもの」を聞くだけで要求が揃う条件自体を、組織ごとに確かめたい。
