---
id: RN-20261213-142434-po-value-stream-boundary
type: raw_note
created_at: '2026-12-13T14:24:34+09:00'
origin: import-PO-Value-Stream-Walkthrough.ja.md:section-01
tags:
- discovery
- intent
relations:
- type: references
  target: RN-20261213-141351-value-stream-assigned-improvement-team
- type: references
  target: RN-20261213-140219-mission-and-current-state
---
# Define value across the equipment handoff

13 December 2026 · imported fictional PO walkthrough · section 01

Source: [PO Value Stream walkthrough](../../docs/project/sources/2026-12-13-po-value-stream-walkthrough.ja.md), section 01. All dialogue, times, measurements and outcomes are fictional explanatory examples. This records a proposed role and workflow, not an executed experiment or evidence of effectiveness. Original Japanese wording is preserved below.

## Original excerpt

## 01　誰に、いつ価値が届くのか

POは「予約が完了したら、仕事を始められますか？」と聞いた。利用者は首を振った。実物を受け取り、使えると確認して初めて作業に入れる。返した人の仕事が終わっても、次の人が待ち続けていることもある。

そこでPOは、**機材が必要になった瞬間から、使い終えた機材が次の人に渡るまで**を一枚に描く。今回のValue Streamの境界だ。

```mermaid
flowchart TD
    A[機材が必要になる] --> B[空き状況を確かめる]
    B --> C[利用を調整する]
    C --> D[受け取って作業する]
    D --> E[返却する]
    E --> F[点検して再貸出を判断する]
    F --> G[次の人に空きを知らせる]
    G --> H[次の人が受け取る]
```

**画面の動き**　予約画面を小さくして、業務全体の流れに置く。予約完了の印がついた後も、機材を待つ人の時計は進み続ける。
