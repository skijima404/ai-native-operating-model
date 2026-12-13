---
id: RN-20261213-142434-po-value-hypothesis-guardrails
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-05
tags:
- discovery
- evidence
- intent
relations:
- type: references
  target: RN-20261213-140220-value-hypothesis-stress-test
---
# Define value, guardrails and interruption conditions

13 December 2026 · imported fictional PO walkthrough · section 05

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 05. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 05　価値仮説を置き、どう外れるかを先に考える

> 点検完了時に緊急用の取り置きを確認し、その場で次の人に連絡すれば、緊急利用を妨げずに、機材を早く渡せるはずだ。

POは現場と一緒に、試行前の2週間と試行中の2週間を同じ定義で比較することにした。以下は複数件を集計する想定で、シーン02の一件とは別の数値例。

| 観点 | 指標 | 試行前 | 目標・判断条件 |
|---|---|---:|---|
| 先行指標 | 点検完了から次の人への連絡までの中央値 | 35分 | 10分以内 |
| 成果 | 待機者がいる状態で貸出可能になってから引き渡すまでの中央値 | 45分 | 20分以内 |
| 守る条件 | 夜勤の緊急依頼から受け取りまでの90パーセンタイル | 15分 | 15分以内を維持 |
| 副作用 | 担当者の連絡作業時間の合計 | 1勤務20分 | 1勤務25分以内 |
| 中断条件 | 緊急用機材の誤割り当て | 0件 | 1件でも試行を止め、現場責任者が確認 |

電話の記録が欠ける期間は、現場の記録で補ってから比較する。日勤・夜勤の内訳と件数も残す。緊急依頼が少なく傾向を判断できない場合は、全体展開の判断を保留する。

### 人間が仮説を立てた後で、AIに2点だけ問う

1. **欄を横断した矛盾**　夜勤の緊急利用を守ると合意したが、当初の測定計画には電話の依頼時刻がない。
2. **最初に計画を頓挫させる要因**　点検担当者は交代直前に連絡できるのか。連絡が次の勤務に持ち越されれば、更新待ちが連絡待ちに移る。

AIはここで止まる。夜勤担当者が記録方法を、現場責任者が交代時の引き継ぎを決める。POは、何を確認したら判断を変えるかを残す。
