---
id: RN-20261213-155429-pe-business-and-platform-boundary
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-03
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Separate business decisions from common platform capabilities

13 December 2026 · imported PE walkthrough · Scene 03

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 03. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 03　業務の判断と共通機能の境界を決める

「点検が済んだら送信する」を共通Templateに入れると、取り置きを知らないまま通知してしまう。そこで、業務側が下した判断を起点に通知できるようにする。

```mermaid
flowchart TD
    A[人間のUI] --> C
    B[AI Agent] --> C
    subgraph Product[機材管理プロダクト]
        C[貸出条件と権限を確認] --> D{取り置きの状態}
        D -->|不明| E[現場に確認]
        D -->|確保あり| F[緊急利用を優先]
        D -->|確保なし| G[担当者が貸出可と判断]
    end
    G --> H[判断IDを添えて通知を依頼]
    subgraph Shared[共通サービス]
        H --> I[依頼を受け付ける]
        I --> J[配信結果と訂正履歴を記録]
    end
```

業務側は、判断者、理由、参照した状態、判断時刻を管理する。通知サービスは、判断ID、通知ID、宛先の参照、処理状態、時刻を関連付ける。これで運用時に、必要な権限を持つ担当者が両方の記録をたどれる。電話の内容を丸ごと共通基盤へ複製する必要はない。

**共通化の判断例**　「誰のどの判断に基づく通知かを追える」は他の業務でも検証する価値がある。「夜勤を優先する」はこの業務のルールとして残す。
