---
id: RN-20261213-161954-security-review-design-and-shared-vision
type: raw_note
created_at: '2026-12-13T16:19:54+09:00'
origin: conversation
tags:
- architecture
- knowledge
- security
relations:
- type: references
  target: RN-20261213-161526-security-knowledge-purposes
- type: references
  target: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
---
# Separate Security review knowledge and design guidance under shared architectural intent

13 December 2026 · author clarification of Security knowledge structure

Security needs both review knowledge and design-guide-like knowledge. The part that defines the desired good world from Vision can belong within EA’s Architecture Knowledge Graph, rather than requiring a separate Security vision graph.

## Original wording

> こっちもレビュー用のKnowledgeと、設計ガイド的なものが必要でしょう。
> Visionから「良い世界」を定義する部分はEAのArchiteecture Knowledge Graphの一部で良さそうです。

## Scope and relation to earlier sources

This clarifies purposes, not a physical storage or implementation decision. The earlier Security Failure Model and Threat Modeling Assistant reference knowledge remain relevant review uses. Security design guidance should be made explicit rather than treating all security knowledge as material for detecting omissions in an existing draft. How cases and countermeasures are shared between review and design uses is not yet specified.

The source does not claim that Security design guidance is already implemented, that every knowledge collection is a graph, or that sharing the desired-world definition transfers all specialist knowledge ownership to EA. The human-first threat-modeling proposal remains unchanged.
