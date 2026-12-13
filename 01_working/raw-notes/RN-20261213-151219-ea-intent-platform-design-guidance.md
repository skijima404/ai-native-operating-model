---
id: RN-20261213-151219-ea-intent-platform-design-guidance
type: raw_note
created_at: '2026-12-13T15:12:19+09:00'
origin: conversation
tags:
- architecture
- intent
- platform
- roles
relations:
- type: references
  target: RN-20261213-150646-ea-platform-boundaries
- type: references
  target: RN-20261213-150645-ea-repository-preparation
---
# Embed EA intent in the platform and guide design

13 December 2026 · author clarification of the EA role

The author expects EA intent to be embedded in the platform provided by Platform Engineering (PE). With that in place, EA’s role is to provide design guidance. This clarifies the organizing emphasis of the EA flow; it does not specify that EA has no other responsibilities.

## Original wording

> EAのINtentはPlatform Service (PE) のPlatformに埋め込まれると思う。
> その上でEAがやるべきなのは設計のガイダンスをすることかなと。

## Scope

This is a proposed responsibility relationship, not evidence of an implemented platform or its effects. The exact platform mechanisms, enforcement levels and division of work remain unspecified. Earlier examples of Golden Paths, templates, APIs and controls are candidate mechanisms, not a prescribed implementation. Design guidance should remain the visible organizing emphasis when describing EA’s involvement alongside the PO. No exclusive role boundary or new Artifact is adopted here.
