---
id: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
type: raw_note
created_at: '2026-12-13T15:27:27+09:00'
origin: conversation
tags:
- architecture
- knowledge
- platform
relations:
- type: references
  target: RN-20261213-150645-ea-repository-preparation
---
# Distinct purposes for EA knowledge, informed by implementation experience

13 December 2026 · author clarification based on implementation and PoC work

The author identifies the knowledge structures as outputs of work already being implemented or prototyped, rather than solely a future proposal. The scope below preserves the distinction between that reported experience and independently inspected evidence.

## Architecture Knowledge Graph

Defines good architecture directed toward an Architecture Vision, including Principles. The author positions it as a main reference through approximately TOGAF ADM Phase F. This is the intended use in the author’s model, not a claim that TOGAF mandates this exact knowledge product. The author points to `ai-assisted-ea-demo` as an implementation sample.

## EA Failure Model

Also represented as a Knowledge Graph. It provides review perspectives for EA Architecture Review, addressing when and which risks have been addressed. The author points to `architecture-review-knowledge` as an implementation sample. This statement does not establish that the sample alone implements live risk tracking for a particular initiative.

## Design guide: why it was separated

The author initially tried to combine the design guide and Architecture Knowledge Graph into a tree. Building it exposed a difference in purpose: the graph defines the ambitious desired future, while practical system design must balance that future against all other inputs and constraints to avoid major defects. The design guide was therefore separated. This is reported implementation experience and rationale, not an inference from the author’s role or a controlled comparison.

## Implementation and operations failure knowledge

Accumulates experiential rules such as an implementation approach being prone to memory leaks. The example explains the kind of knowledge, not a specific validated incident or universal rule.

## Original wording

> これはすでに今実装したりPOCしたりしているもののアウトプットなのですが、
>
> Architecture Knowledge Graph
> Architecture Visionを目指してPrinciplesなども含めた、良いアーキテクチャを定義したKnowledge Graph。
> これはTOGAFのADMのフェーズFあたりまでのメイン参照資料となる。
> (実装サンプルがGitHubにあり: ai-assisted-ea-demo)
>
> EA Failure Model
> これも実装形態としてはKnowledge Graphとなりますが、EAのArchitecture Reviewのレビュー観点を提供。
> いつ、どんなリスクを潰し込めているかを提供
> (実装サンプルがGitHubにあり: architecture-review-knowledge)
>
> 設計ガイド
> これは最初Architecture Knowledge Graphと合わせてツリーにしようかと思ったのですが、分離しました。
> 作ってみると、Architecture Knowledge Graphはあくまで手の届かない将来が定義されないといけないのに対し、設計ガイド相当のものは、実際にシステムが作られる時の現実的に、欲しい未来以外の全てのインプットとのバランスをとって大きな瑕疵のないものを作る必要があるため、そもそも設計の目的が異なるということがわかっています。
> そのためこれは分離。
>
> 実装・運用のFailure Knowledge
> 例えば「こんな実装はメモリリークが起きやすい」などの経験則を蓄積するもの

## Boundaries

Two structures are explicitly identified as Knowledge Graphs. The representation of the design guide and implementation/operations failure knowledge is not specified. The author’s experience supports why these purposes were separated; it does not validate the entire operating model, its AI effects or its proposed bottlenecks. Source code execution and operational deployment were not demonstrated in this statement. No exclusive ownership of all operational knowledge by EA is inferred.
