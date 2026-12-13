---
id: ST-connected-operating-model
type: storyline
status: proposed
tags:
- cross-domain
- intent
- operating-model
relations:
- type: derived_from
  target: OBS-20261213-145610-po-connected-flow
- type: derived_from
  target: HYP-20261213-150646-ea-alongside-po
- type: derived_from
  target: HYP-20261213-155429-pe-intent-to-platform-flow
- type: derived_from
  target: HYP-20261213-161527-security-risk-and-judgment-flow
- type: derived_from
  target: HYP-20261213-163624-development-delivery-flow
- type: derived_from
  target: HYP-20261213-163624-ops-day2-learning-flow
- type: derived_from
  target: OBS-20261213-175318-intent-linked-development-traceability
- type: derived_from
  target: OBS-20261213-175318-machine-readable-human-readiness
- type: derived_from
  target: OBS-20261213-175318-distinct-knowledge-purposes
- type: derived_from
  target: OBS-20261213-175318-shared-platform-operating-direction
- type: derived_from
  target: HYP-20261213-175318-downstream-capacity-and-business-value
- type: derived_from
  target: HYP-20261213-175318-revise-selection-and-review-knowledge
- type: references
  target: RN-20261213-180512-goal-attainment-and-effective-experiment-kgis
- type: references
  target: RN-20261213-182214-ea-capability-through-review-practice
- type: references
  target: RN-20261213-182621-common-model-and-local-process-boundary
- type: references
  target: RN-20261213-183030-visible-failure-signals-and-local-detection-design
---
# AI Native SDLC Operating Model: a connected flow

Proposed integrated account of twelve proposed Analyses, reviewed favorably by the author. This arranges their existing directions and hypotheses for review; it does not adopt an Artifact, validate effects or prescribe a fixed sequence of stage gates. EA, PE, Security and Ops participate throughout the work rather than receive a finished item in turn.

## Organizing idea

A Value Stream improvement team starts from business purpose, explores alternatives, agrees on concrete changed work, delivers within explicit conditions, and uses operational evidence to revise both the solution and the knowledge guiding future decisions. Intent-linked repository assets preserve the connection across these activities. AI supports broader exploration and routine execution; human capacity, authority, evidence and learning remain visible constraints.

## Continuous foundation

EA maintains desired architectural direction and distinct practical design/review knowledge. Security shares the desired-world definition while maintaining specialist guidance and review knowledge. Human EA focuses on intent updates and high-risk support; AI-EA handles ordinary advice and review in the proposed division of work. Human-first threat modeling remains a specific learning opportunity, not an exception to be automatically removed by routine delegation.

Review activity also has a capability-development role: people can develop EA judgment through participation rather than the model presuming that fully developed EAs are already available. Account for this role when delegating work to AI. Participation and development arrangements depend on each organization; no common training process is prescribed. See the [EA capability clarification](../raw-notes/RN-20261213-182214-ea-capability-through-review-practice.md).

PE combines this intent with developer needs and operational requirements in usable services, contracts, Golden Paths, isolated previews, checks, permissions and investigation support. Golden Paths guide AI and enforce mandatory constraints where applicable. EA and PE shape a shared operational approach, on which security standards are developed. This foundation evolves alongside initiatives; a new template does not automatically update deployed consumers.

## One improvement through the lifecycle

| Work and connections | Proposed AI-enabled change | Possible next constraint, not an observed result |
| --- | --- | --- |
| 1. PO and the Value Stream team reconstruct current work from people and records. Capture fragments and seek improvement opportunities. | Retrieve overlooked connections and broaden the candidate pool. | Unrecorded business practice, missing participants and evidence. |
| 2. Clarify why to change: intended outcome, KPI, baseline, guardrails and provisional future operating manual. Link the Intent to proposals and related assets. EA and Security contribute early feasibility and risk questions. | Compare existing services/data, surface gaps and pressure-test more alternatives. | Interpreting unfamiliar possibilities, confirming real asset semantics and identifying data owners. EA is not blanket owner of all required data. |
| 3. Make options testable through scenarios, prototypes or initial implementations on PE-supported paths. Use AI Persona Tests early and retain predictions and rejection reasons. | More ideas and experiments become feasible; implementation may be fast enough to serve as the demonstration. | Selection quality, experiment cost and maintainability under repeated rebuilding. |
| 4. Use scarce human tests and concrete demonstrations or the provisional operating manual to form agreement. Check selected and some rejected options. Understand residual risk with the authorized Risk Owner. | AI exploration can supply a broader candidate pool and expose overlooked questions. | Human coordination, understanding, decision capacity and the quality of the selection process. |
| 5. Develop and verify iteratively within purpose, design guidance and platform constraints. Preserve threat models, acceptance evidence and investigation capability. | Coding and change review can progress faster; CI checks repeatable conditions while AI surfaces potential assumption changes. | Confirming semantic fit, changed assumptions and review findings. Concrete agreement may require returning to the preceding activities. |
| 6. Represent agreement and other readiness conditions in machine-readable form for the relevant action, version and scope. Co-design this with branch/environment strategy. | Agents and CI/CD can act from explicit conditions rather than infer permission from silence. | Keeping agreement valid across changes and maintaining the decision/evidence links. |
| 7. Merge, deploy, activate/release and expand use under their respective conditions. Deliver the confirmed behavior, operating procedures and evidence-bearing handoff. | Authorized delivery steps can be automated; blue/green is one candidate deployment/release mechanism. | User absorption, operational preparedness and residual risk. Branch-until-agreement is another option, not a mandated policy. |
| 8. Observe business outcomes and technical behavior. Ops uses prepared Context to discover permitted sources, retrieve scoped live Evidence and bound conclusions. Recover within the appropriate authority. | AI can perform more routine discovery, correlation and investigation through the common path. | Missing evidence, causal uncertainty and business recovery. Investigation permission is distinct from permission to change the system. |
| 9. Retain the investigation path and return findings to the responsible work. Revise the Current State and next opportunity. | Reusable context can inform later investigations and earlier design questions. | Generalization, knowledge maintenance, migration and checking whether the next case actually improves. |

These activities overlap and repeat. A runnable experiment may precede detailed agreement; a changed assumption may return work to discovery. The conceptual flow is not a requirement to complete documentation before learning. Durable machine-readable records support continuity; prototypes and manuals support shared understanding. Preview success does not authorize production reuse or release.

## What connects the flow

- **Traceability:** what purpose a change serves, which assets and decisions it relates to, and where to find its context. The supplied development reference demonstrates a documented purpose-to-specification structure, not verified end-to-end outcome traceability.
- **Readiness:** whether conditions hold for a specific next action. Human agreement, technical verification, deployment and activation are distinct. Recording readiness does not itself enforce runtime authority.
- **Knowledge purposes:** desired architecture, practical guidance, review perspectives and implementation/operations experience are related but not interchangeable. Prepared Context and event-specific Evidence are a separate distinction.
- **Shared platform and operating approach:** reusable capabilities carry EA/Security intent into development and investigation while preserving product rules and source-specific access semantics.

## Two feedback loops

**Improve the work.** Business outcomes and changed waiting return to PO; behavior defects return to Development/QA; changed risk assumptions return to Security and the Risk Owner; recurring design issues return to EA; shared capability gaps return to PE; investigation gaps return to Ops and the relevant evaluation work. Retain learning even when code or environments are discarded.

**Improve how the work is judged.** Compare persona predictions with human responses, inspect some low-risk/rejected cases, and revise applicable knowledge when evidence warrants it. Evaluate changes on later cases. Different domains retain different correctness criteria; absence of an incident after mitigation is not proof of a false alarm.

The two cross-domain hypotheses remain untested: local AI acceleration may encounter downstream capacity limits, and revisiting apparent negatives may improve later selection/review. They direct attention and possible learning; they do not establish outcomes or recurring Patterns.

## Visibility of critical conditions

Make signs of incorrect or inapplicable Knowledge reuse, isolated optimization of effective-experiment proportion, and imbalance between change volume and acceptance capacity visible through metric design, reviews and exception reporting. Numerical metrics alone may not expose incorrect Knowledge. These mechanisms should help people notice when assumptions need reconsideration; their effectiveness is not established here.

Each organization designs the specific indicators, thresholds and response methods. The common model does not prescribe dashboards, review cadences, escalation workflows or automatic stopping rules. This [confirmed visibility direction](../raw-notes/RN-20261213-183030-visible-failure-signals-and-local-detection-design.md) identifies conditions to watch without attempting to design every organizational process.

## Common model and local design

The shared account retains purpose, cross-domain connections, consequential constraints and learning opportunities. Concrete staffing, training, coordination and governance arrangements depend on organizational circumstances. An open implementation question is not automatically a gap that this model must close; see the [scope decision](../raw-notes/RN-20261213-182621-common-model-and-local-process-boundary.md).

## Open connections retained

1. End-to-end representation from business Intent through deployed behavior to operational outcomes remains to be specified; the reference schema is not adopted wholesale.
2. Agreement cadence, action-specific readiness, invalidation and decision authority remain open. No universal merge or release strategy is selected.
3. Knowledge stewardship, revision criteria, platform migration and exceptions require local design. Shared architecture does not assign all source-data ownership to one team.
4. Human test/acceptance capacity and business outcomes require actual observation. More ideas, code or investigations alone do not establish improved value.

AI coding evolution remains a Raw Note at the author's requested level. SDD comparison remains deferred. The twelve source records keep their proposed statuses; this integrated storyline is proposed following author review and has not been selected as a publication Artifact.

## Source map: six domain and six cross-domain Analyses

- [PO](../../02_analysis/observations/OBS-20261213-145610-po-connected-flow.md)
- [EA](../../02_analysis/hypothesis-episodes/HYP-20261213-150646-ea-alongside-po.md)
- [PE](../../02_analysis/hypothesis-episodes/HYP-20261213-155429-pe-intent-to-platform-flow.md)
- [Security](../../02_analysis/hypothesis-episodes/HYP-20261213-161527-security-risk-and-judgment-flow.md)
- [Development / QA / CI/CD](../../02_analysis/hypothesis-episodes/HYP-20261213-163624-development-delivery-flow.md)
- [Ops / Day 2](../../02_analysis/hypothesis-episodes/HYP-20261213-163624-ops-day2-learning-flow.md)
- [Intent traceability](../../02_analysis/observations/OBS-20261213-175318-intent-linked-development-traceability.md)
- [Machine-readable readiness](../../02_analysis/observations/OBS-20261213-175318-machine-readable-human-readiness.md)
- [Distinct knowledge purposes](../../02_analysis/observations/OBS-20261213-175318-distinct-knowledge-purposes.md)
- [Shared operating architecture](../../02_analysis/observations/OBS-20261213-175318-shared-platform-operating-direction.md)
- [Downstream capacity hypothesis](../../02_analysis/hypothesis-episodes/HYP-20261213-175318-downstream-capacity-and-business-value.md)
- [Selection and review revision hypothesis](../../02_analysis/hypothesis-episodes/HYP-20261213-175318-revise-selection-and-review-knowledge.md)

## 13 December 2026 · subsequent KGI clarification

The author proposes evaluating the model through goal-attainment lead time and the proportion of effective experiments among all experiments needed to reach the goal; see the [source clarification](../raw-notes/RN-20261213-180512-goal-attainment-and-effective-experiment-kgis.md). Measurement feasibility is intentionally deferred. Goal boundaries, the experiment unit and effectiveness criteria remain open, including whether useful rejection or redirection counts as effective. These candidate KGIs sharpen the intended evaluation without establishing results or revising the twelve proposed Analyses.

Interpret effective-experiment proportion alongside goal-attainment lead time rather than maximizing the ratio in isolation. A lower proportion may accompany broader useful exploration and earlier goal attainment; this is a possibility, not an observed result. The visibility direction above retains the risk that ratio optimization narrows exploration. Specific definitions, thresholds and responses remain local design choices.

13 December 2026 · incorporated the author’s subsequent clarifications on EA capability development, critical-condition visibility and the boundary of local process design. The storyline remains proposed; no new effect validation or publication adoption is implied.
