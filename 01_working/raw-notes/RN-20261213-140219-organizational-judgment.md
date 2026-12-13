---
id: RN-20261213-140219-organizational-judgment
type: raw_note
created_at: '2026-12-13T14:02:19+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 00
tags:
- architecture
- knowledge
- platform
relations:
- type: references
  target: RN-20261213-114954-architecture
- type: references
  target: RN-20261213-134404-template-rationale
---
# Make organizational judgment usable

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 00. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 00　組織の判断基準を、使える状態にする

「金星に住もう」と言えるくらい遠くに目標を置く。現在の制約下でどこまで近づけるかをTransition Architectureで示す。技術や組織の変化に合わせて経路を見直す。

**実践から得た気づき**　Visionを頂点に設計ガイドまで階層化しようとすると、適切な親が見つからなくなる。ADMで問うのはVisionへの貢献度。個別設計で問うのは整合性や考慮漏れ。戦略が変わっても復旧時の整合性は検討する必要がある。

| 知識体系 | 答える問い |
|---|---|
| Architecture Vision・Principles | 何を目指し、どんな判断を優先するか。Security Principlesもここに置く |
| EA Failure Model | どの症状や構造的原因が成功条件を脅かすか |
| 設計ガイド | その懸念を具体化するには何を確認すべきか |
| 実装・運用のFailure Knowledge | どの条件で実際に壊れたか。どんな証拠で再構成できたか |
| Security Failure Model | 企画・設計のどこにセキュリティ上の懸念があるか |
| 脅威モデリング支援用の知識 | 過去の事例や推奨対策に照らして、人間の分析に何が抜けているか |

それぞれの更新理由と管理者を保ち、対象サービスや設計判断を介して横断参照する。物理的なデータベースの数は未決定。

EAとPlatform Teamは、原則をReference Architecture、設計パターン、標準技術へ具体化する。Software Template、Platform API、パイプラインなどを組み合わせたGolden Pathに判断を埋め込む。利用者は標準経路で迷わず進め、例外時には判断の理由まで遡れる。これが「EAの意図をPlatformに隠蔽する」という意味。
