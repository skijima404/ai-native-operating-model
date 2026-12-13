---
id: RN-20261213-142434-po-current-state-waiting
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-02
tags:
- discovery
- evidence
relations:
- type: references
  target: RN-20261213-140219-mission-and-current-state
---
# Reconstruct waiting in the Current State VSM

13 December 2026 · imported fictional PO walkthrough · section 02

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 02. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 02　Current State VSMで、空白の60分を分解する

POはワークショップで一件の貸し出しを再現する。次の利用者は16時の時点ですでに待っていた。現場が時系列を描き、AIが照合可能な記録を横に並べる。

| 時刻 | 現場で起きたこと | 確認に使った情報 | 直前からの時間 |
|---|---|---|---:|
| 16時00分 | 機材が返却台に戻る | 返却票 | 起点 |
| 16時05分 | 点検が終わり、貸出可能になる | 点検記録 | 5分 |
| 16時45分 | 担当者がまとめて台帳を更新する | 更新履歴 | 40分 |
| 16時55分 | 次の人が空きに気づく | 本人への聞き取り | 10分 |
| 17時00分 | 機材を受け取る | 貸出票 | 5分 |

この一件では、点検完了から受け取りまでの55分のうち40分を台帳の更新待ちが占めた。POは「この40分は、ほかの日にも発生するのか」と問いを置く。まだ全体への効果はわからない。

**AIに頼むこと**　記録を突き合わせられる範囲で、機材別、時間帯別に同じ区間を集計する。時刻が欠けた案件は別に数える。

**人間が確かめること**　点検が終わった機材は、いつでも次の人に渡してよいのか。ここで夜勤担当者が口を挟む。

> 「夜は電話で緊急用に取り置くことがあります。台帳は翌朝まとめて直しています」
