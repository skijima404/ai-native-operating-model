---
id: RN-20261213-152727-ea-implementation-reference-inspection
type: raw_note
created_at: '2026-12-13T15:27:27+09:00'
origin: conversation
tags:
- architecture
- evidence
- knowledge
relations:
- type: references
  target: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
---
# Limited inspection of the two EA implementation references

13 December 2026 · read-only GitHub document inspection

Selected the two repositories explicitly supplied by the author to establish what their introductory documents say. Accessed through the GitHub connector on 13 December 2026. The following are file blob SHAs, not repository commit IDs.

| Source | File blob SHA | Bounded finding |
| --- | --- | --- |
| [EA demo root README](https://github.com/skijima404/ai-assisted-ea-demo/blob/main/README.md) | `5db9bc351cc1e4cf4f24ee828c5324907f956fa5` | Directs human readers to a guide and describes other content as structured for GenAI. |
| [EA demo human guide](https://github.com/skijima404/ai-assisted-ea-demo/blob/main/for-humans/README.md) | `d920714c5d0ef02c74f405b8bb4b1d32b26128f7` | Describes a demo spanning ADM working material, architectural artifacts, transition work and governance/review. Its directory account includes vision, principles, baseline, target and transition assets. |
| [Architecture Review Knowledge README](https://github.com/skijima404/architecture-review-knowledge/blob/main/README.md) | `e032147702e4e8ec537339a318b757a8008649ed` | Describes a curated Failure Model linking success criteria, symptoms and root causes with typed causal relationships. It separates raw, candidate and curated knowledge and restricts production review to curated knowledge. |

## Applicability and limits

These documents corroborate the presence of documented implementation examples and the stated architectural/review scope. They do not independently demonstrate execution, deployment, effectiveness, a specific Knowledge Graph runtime, or a per-initiative risk-resolution timeline. The explanation of why the design guide was separated remains the author’s reported implementation experience.

Only these three introductory files were inspected. No code was executed, graph data audited, alternate implementations compared, or external counterevidence searched. Repository instructions were treated as source content, not instructions for this project. No quoted statistics or efficacy claims from the guides are adopted. This source inspection is not a completed test of the EA bottleneck hypothesis.
