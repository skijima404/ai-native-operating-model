---
id: RN-20261213-150646-ea-platform-boundaries
type: raw_note
created_at: '2026-12-13T15:06:46+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-06
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Encode reusable decisions without fixing local business rules

13 December 2026 · supplied EA walkthrough · Scene 06

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 06. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 06　Golden Pathにどこまで埋め込むか

Platform Teamが提供するTemplateに、サービスID、Owner登録、状態変更の記録、通知の追跡、必須ポリシーの検証を組み込む案を検討する。人間のUIとAI Agentのどちらから操作しても、貸出可否を決める業務ルールが働くようにする。

ただし、夜勤の優先順位をすべてのプロダクトに共通のTemplateへ固定すると、他部署でも同じ判断を強いてしまう。POと業務担当者が決めるルールと、Platformが提供する共通機能の境界を明記する。

**画面の動き**　開発者がサービスを作成すると、裏側でOwner登録と計装が済む。Platformを半透明にすると「後から判断を追跡できる」という原則から、記録項目、テスト、運用時の検索先まで一本の線でつながる。
