---
id: RN-20261213-150646-ea-joint-design-judgment
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-05
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Review an explicit design with unresolved assumptions

13 December 2026 · supplied EA walkthrough · Scene 05

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 05. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 05　設計案を囲んで、誰がどの判断をするかを決める

EAが持ち込むのは、未確認の前提を明示した構成案。AIによるTarget Architectureの自動生成は、将来検証したい仮説として残す。

```mermaid
flowchart TD
    A[点検完了] --> B{緊急確保を確認できたか}
    B -->|不明| C[保留して担当者に確認]
    B -->|確保あり| D[緊急利用を優先]
    B -->|確保なし| E[担当者が貸出可能と判断]
    E --> F[既存サービスで通知]
    F --> G[受け渡し時に最新状態を確認]
```

- **EA** は、部門間で「貸出可能」の意味が揃い、共有資産を使えるというVisionに近づくかを見る。
- **Solution / System Architect** は、取り置きが途中で変わった場合の整合性、取消、再確認、復旧を設計する。
- **Securityと現場** は、自分たちでリスクを洗い出してからAIに見落としを問う。勤務交代後に誰が通知を閲覧できるべきかを確認する。
- **Risk Owner** は残存リスクと再判断条件を理解して受容可否を決める。**事業責任者** が試行範囲を決める。

### 設計判断の記録例

| 項目 | 内容 |
|---|---|
| 判断 | 一拠点で既存の通知機能を再利用する。初回は担当者が貸出可否を判断する |
| 理由 | 電話の取り置きがある間は、台帳だけで判断できない |
| 見送った案 | 点検完了と同時に自動通知する |
| 試行条件 | 取消・復旧の確認、夜勤の計測、連携先の容量確認を終える |
| 再検討の契機 | 取り置きが即時共有されるようになった場合、または緊急利用が遅れた場合 |
