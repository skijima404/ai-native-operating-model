---
id: RN-20261213-150646-ea-state-and-information
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-01
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Overlay business state and information on the Value Stream

13 December 2026 · supplied EA walkthrough · Scene 01

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 01. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 01　POと同じValue Streamに、情報の流れを重ねる

POが現場と描いたCurrent State VSMに、EAは「その時点で誰が何を知っていたか」を書き足す。

| 時刻 | 実際の機材 | システムからわかること |
|---|---|---|
| 16時00分 | 返却台にある | 返却票には記録済み |
| 16時05分 | 点検を終えた | 点検記録には合格とある。予約台帳は未更新 |
| 16時45分 | 次の利用者を待っている | 台帳に空きが反映された |
| 16時55分 | まだ返却台にある | 次の利用者が表示に気づいた時刻は聞き取りで判明 |
| 17時00分 | 次の人が受け取った | 貸出票に記録された |

当初の仮説は「点検完了を通知すれば、台帳更新までの40分を省ける」。夜勤担当者が「緊急の取り置きは電話で受けて、台帳には翌朝記入します」と補足する。

ここでEAは「点検済み」「予約の記載なし」「貸出可能」を分けて書く。**記録がないことを、取り置きがない証拠にできるか。** この問いに答えられるまで、自動通知の可否は保留する。
