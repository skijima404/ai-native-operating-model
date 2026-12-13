---
id: RN-20261213-174516-intent-driven-development-traceability-reference
type: raw_note
created_at: '2026-12-13T17:45:16+09:00'
origin: conversation
tags:
- delivery
- intent
- traceability
relations:
- type: references
  target: RN-20261213-134404-traceability-as-context
- type: references
  target: RN-20261213-164713-machine-readable-agreement-and-readiness
- type: references
  target: RN-20261213-173926-defer-sdd-integration-question
---
# Intent Driven Development traceability reference

13 December 2026 · author clarification and bounded repository inspection

The author identifies their Intent Driven Development mechanism as the basis of the operating-model image and supplies ai-development-demo specifically for its traceability.

## Original wording

> 私は私のIntent Driven Developmentの仕掛けを中心に作ってる

> traceabilityがありますね。これのイメージ。

## Inspected reference

- [README](https://github.com/skijima404/ai-development-demo/blob/main/README.md), blob `f9a8dd474c63ba3d28ad56f119da37fd1ec6addc`: describes a chain from Vision through Value Streams and Intents to enabler/feature proposals, UI specifications and implementation specifications. The repository retains current truth beyond chat context.
- [Intent registry](https://github.com/skijima404/ai-development-demo/blob/main/docs/traceability/intent-registry.md), blob `4a0488d3048cfc65cf89fd950e6e4bee5493f8ff`: links proposals and specifications by intent, includes related enablers, and separates stage from status. Its definition of approved means permission to proceed to the next stage; inspected entries are draft.
- [Development-loop concept](https://github.com/skijima404/ai-development-demo/blob/main/docs/product/concepts/business-demo-development-loop.md), blob `9950d597a791d54509c9d082ea69d3da52d439c9`: describes request clarification, durable specifications, bounded AI implementation, human review, delivery preparation, GitOps deployment and rollback as a demo flow.
- [Traceability checker documentation](https://github.com/skijima404/ai-development-demo/blob/main/docs/operations/traceability-checker.md), blob `5ec2b9f6e83018be004b08f7992343b3b78413dd`: specifies registry consistency, required metadata/sections, referenced-path existence and lightweight readability checks. Semantic consistency between implementation changes and specifications is explicitly outside the current scope.

## Working connection and limits

This is a concrete reference for keeping purpose connected to downstream development assets and for representing progression in machine-readable form. The registry's approval definition is relevant to the earlier readiness discussion, but does not establish the full action/version/evidence/invalidation model discussed there.

Inspection covered documentation, not execution of the checker or validation of deployment, rollback or business outcomes. This reference does not automatically adopt its schema into the operating model. Keep the SDD comparison deferred and the reviewed Development Analysis unchanged.
