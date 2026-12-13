---
id: RN-20261213-152911-ai-ea-routine-guidance-human-focus
type: raw_note
created_at: '2026-12-13T15:29:11+09:00'
origin: conversation
tags:
- architecture
- delegation
- platform
- roles
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
- type: references
  target: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
- type: references
  target: RN-20261213-150646-ea-implementation-drift
---
# AI-EA handles routine guidance while human EA focuses on intent and high risk

13 December 2026 · author clarification of the operating model

AI-EA is intended to conduct ordinary architecture reviews and project advice. Human EA spends time updating the EA intent to be embedded in the platform and directly supporting high-risk projects. This makes AI-EA a provider of routine design guidance, rather than merely a search assistant for a human who still conducts every review.

## Original wording

> そんでもって普通のレビューやプロジェクトのアドバイス等はAI-EAが実施し、人はプラットフォームに埋め込むべきEA Intentの更新、リスクの高いプロジェクトの直接支援とかに時間を使うイメージ。

## Scope and limits

This is the proposed division of work, not a report that autonomous reviews have been deployed or evaluated. Human focus areas are examples, not an exhaustive job description. The statement does not transfer residual-risk acceptance or business decision authority to AI, nor require human sign-off on every routine AI-EA recommendation.

Risk classification, escalation triggers and review coverage remain unspecified. Earlier source proposals for sampling low-risk assessments are relevant context for detecting misses, but this clarification does not select a sampling policy or quantitative risk threshold. Platform implementation responsibilities remain distinct from human EA updating intent.
