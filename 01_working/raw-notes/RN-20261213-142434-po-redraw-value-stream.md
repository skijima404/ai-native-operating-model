---
id: RN-20261213-142434-po-redraw-value-stream
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-08
tags:
- learning
- operations
- roles
relations:
- type: references
  target: RN-20261213-140220-cross-role-learning-loop
---
# Redraw the Value Stream after observing shifted waiting

13 December 2026 · imported fictional PO walkthrough · section 08

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 08. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 08　デモで終わらず、もう一度Value Streamを描く

デモでは「交代の直前に緊急依頼が入ったら？」を実演してもらう。利用者が自分の仕事を続けられることを確認した後、限定した範囲で試す。運用結果が次のようになったらどうするか。

| 指標 | 試行前 → 試行後の例 | 判断 |
|---|---|---|
| 連絡まで | 35分 → 7分 | 連絡は早くなった |
| 引き渡しまで | 45分 → 18分 | 全体の中央値は目標に届いた |
| 夜勤の緊急利用 | 15分 → 26分 | 守る条件を満たさない |
| 連絡作業 | 20分 → 23分 | 想定した範囲内 |

**POは全体展開を保留するよう提案する。** 夜勤の遅延が通知変更によるものかはまだわからない。夜勤の依頼記録、勤務交代、機材の割り当てを時系列で再現する。繁忙度や機材の種類にも違いがなかったかを確認する。

- 現場とPOは、実際の流れを新しいCurrent State VSMに描き直す。
- 開発と運用は、事象を再構成できなかった箇所の計測を改善する。
- EAとPlatform Teamは、他の業務にも同じ引き継ぎ問題があるかを調べる。
- Securityは、交代時に通知先や閲覧権限の前提が変わった場合に再評価する。

最初の問いは「返した機材はなぜ60分も次の人に届かなかったのか」だった。今度は「誰に、どの時間帯に、待ち時間が移ったのか」。**この問いを持ってPOがもう一度現場へ行くところから、次の企画が始まる。**
