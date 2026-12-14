---
id: RN-20261213-230159-self-service-architecture-review-benefit
type: raw_note
created_at: '2026-12-13T23:01:59+09:00'
origin: conversation
tags:
- architecture
- representation
- roles
relations: []
---
The author clarified the benefit of the AI use case that compares a design with architecture review knowledge / Failure Model. In response to “自分の設計で何を確かめ、修正すべきかを具体化できる”, the author stated: 「アーキテクチャレビューのセルフサービス化ですね！これも、EAに相談するときにはある程度品質の高い設計になっていることでクリティカルな事象に対して相談の時間を使えるメリットがあるかと」. The intended benefit spans preparation and consultation: the system architect can use self-service review to improve the design before consulting EA, and the shared consultation can focus on critical issues. This is distinct from on-demand retrieval of architectural Intent, even if both support self-service. It is an intended benefit, not a measured quality improvement, a mandatory pre-consultation gate, or delegation of final risk acceptance to AI. Capture this at AI-use-case × role-viewpoint granularity; no page implementation is requested by this clarification.
