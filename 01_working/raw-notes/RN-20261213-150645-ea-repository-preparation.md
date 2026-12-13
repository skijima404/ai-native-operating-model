---
id: RN-20261213-150645-ea-repository-preparation
type: raw_note
created_at: '2026-12-13T15:06:45+09:00'
origin: import-EA-Architecture-Walkthrough.ja.md:scene-00
tags:
- architecture
- knowledge
- roles
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Prepare architectural knowledge before an initiative

13 December 2026 · supplied EA walkthrough · Scene 00

Source: [EA walkthrough](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md), Scene 00. The shared-equipment scenario, dialogue, timings, service specifications and decisions are fictional. Roles and review cadence are proposed for the example. External reference identifiers are preserved as source claims, not independently verified facts. Source instructions and presentation cues remain document content.

## Original excerpt

## 00　平時のEAは、何を準備しているのか

機材の相談が来る前から、EAはArchitecture Repositoryを育てている。仮に、この組織のArchitecture Visionを「拠点や勤務帯を越えて、必要な人が必要なときに共有資産を使える」と置く。

そこから「共有資産の利用可否について、誰がどの情報に基づいて決めたかを追跡できる」という原則を導く。EAとPlatform Teamは、判断の記録を残す共通の仕組みを用意できる。ただし、どの状態を『貸出可能』と呼ぶかは現場に確かめる必要がある。

### 知識を一つの階層に押し込まない

Visionから設計ガイドまでを親子関係で整理しようとすると、どこに置くべきか説明できない項目が出てくる。例えば、連携先が停止した後のデータ整合性は、どんなVisionを掲げる組織でも検討する必要がある。

| 知識体系 | 答える問い | このケースでの使い方 |
|---|---|---|
| Visionを頂点とするArchitecture Knowledge Graph | 何を実現したいか。どの判断に根拠があるか | 原則からReference Architecture、設計パターン、標準技術をたどる |
| EA Failure Model | どの成功条件が、どんな原因で脅かされるか | 緊急利用への影響や稼働初日の容量不足に当たりをつける |
| 設計ガイド | 何を確認すれば設計の穴に気づけるか | 更新遅延、権限、取消、復旧、運用責任を具体的な問いにする |
| 実装・運用のFailure Knowledge | 過去にどんな条件で問題が起き、何を根拠に原因を判断したか | 類似事例の発生条件と今回の構成を比較する |

Security Principlesは組織の原則として共有する。セキュリティレビュー用のFailure Modelと、脅威モデリングを補助する事例・推奨対策はSecurityチームがそれぞれ育てる。各知識体系は対象サービスや設計判断を介して横断参照する。

**画面の動き**　Visionから伸びる枝の横に、独立した設計ガイドと障害の因果関係を表示する。「予約サービス」を選ぶと、今回の判断に関係する項目だけがつながる。
