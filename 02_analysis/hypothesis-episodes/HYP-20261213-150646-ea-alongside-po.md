---
id: HYP-20261213-150646-ea-alongside-po
type: hypothesis_episode
status: proposed
tags:
- architecture
- discovery
- knowledge
- platform
knowledge_basis:
- recorded_statement
- practitioner_experience
- external_research
- reasoned_synthesis
approach: not_selected
result: not_tested
disposition: not_decided
skip_reason: The supplied scene-level Raw Notes already preserve bounded source passages.
  A separate extraction-only Observation would duplicate them; this draft directly
  distinguishes recorded activities from inferred constraint shifts.
relations:
- type: derived_from
  target: RN-20261213-150645-ea-repository-preparation
- type: derived_from
  target: RN-20261213-150646-ea-state-and-information
- type: derived_from
  target: RN-20261213-150646-ea-existing-asset-fit
- type: derived_from
  target: RN-20261213-150646-ea-risk-led-investigation
- type: derived_from
  target: RN-20261213-150646-ea-assumptions-and-evidence
- type: derived_from
  target: RN-20261213-150646-ea-joint-design-judgment
- type: derived_from
  target: RN-20261213-150646-ea-platform-boundaries
- type: derived_from
  target: RN-20261213-150646-ea-implementation-drift
- type: derived_from
  target: RN-20261213-150646-ea-learning-across-initiatives
- type: references
  target: OBS-20261213-145610-po-connected-flow
- type: references
  target: RN-20261213-150646-po-review-and-ea-walkthrough
- type: derived_from
  target: RN-20261213-151219-ea-intent-platform-design-guidance
- type: derived_from
  target: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
- type: derived_from
  target: RN-20261213-152727-ea-implementation-reference-inspection
- type: derived_from
  target: RN-20261213-152911-ai-ea-routine-guidance-human-focus
- type: derived_from
  target: RN-20261213-153010-ea-scarcity-and-delegation-rationale
- type: derived_from
  target: RN-20261213-153330-inventory-data-suggestions-and-ownership-boundary
---
# EA alongside the PO: routine AI-EA guidance, focused human expertise

## Scope and claim

This proposed Analysis connects EA activities to the [PO flow](../observations/OBS-20261213-145610-po-connected-flow.md). EA work begins before a particular initiative and continues through discovery, implementation and cross-initiative learning. It is not a final review gate appended to PO work.

The author’s subsequent clarification places EA intent in the platform provided by PE and emphasizes EA’s design guidance alongside the PO. Read the activities below through that relationship: platform-embedded intent supplies reusable mechanisms, while EA helps apply architectural reasoning to the design at hand. This does not establish that all intent can be encoded or that guidance is EA’s only responsibility.

Working claim: for an improvement that depends on existing shared services, delegating routine review and advice to AI-EA can make evidence confirmation and escalation to human judgment the dominant remaining constraint in reaching a justified architectural decision. This is an assessable hypothesis, not a result. The scenes below show where that proposed shift might appear across the wider flow.

## Knowledge basis

Recorded statements come from the nine source scenes listed below. The AI activities are proposed or fictional, not observed effects. Reasoned synthesis connects them to the PO flow and identifies possible next constraints in the final column. Source inspection establishes what was proposed; it does not establish its effectiveness. The publicly referenced failure-model identifiers were not independently checked here and are not used as validated evidence. Subsequent source inspection and practitioner clarification are scoped below.

## EA knowledge structures and their different purposes

The [author’s implementation clarification](../../01_working/raw-notes/RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience.md) identifies work already implemented or undergoing PoC. Do not describe the entire knowledge foundation as hypothetical merely because the constraint-shift claim remains untested.

| Knowledge structure | Purpose and use | Representation and basis |
| --- | --- | --- |
| Architecture Knowledge Graph | Defines the good architecture aimed at by Architecture Vision, including Principles; the author uses it as a main reference through approximately ADM Phase F. | Explicitly a Knowledge Graph; an implementation sample is named. This is the author’s intended ADM use, not a TOGAF requirement asserted here. |
| EA Failure Model | Supplies Architecture Review perspectives about when and which risks are addressed. | Explicitly a Knowledge Graph; a second implementation sample is named. Per-initiative risk tracking behavior has not been independently verified. |
| Design guide | Helps practical system design balance the desired future with other inputs and constraints to avoid major defects. | Separated from the vision-centered tree after building it exposed different purposes. Graph representation is not specified. |
| Implementation/operations failure knowledge | Preserves experiential rules about failure-prone implementation conditions, such as patterns associated with memory leaks. | Accumulated experience is the intended content; neither graph representation nor a particular validated incident is specified. |

**Practitioner experience:** applies specifically to the author’s implementation/PoC account and the discovery that the aspirational graph and practical design guide serve different purposes. The graph maintains the direction of aspiration; the guide helps design under real constraints. They are related references, not one hierarchy with interchangeable purposes.

**External research:** limited to the three introductory GitHub files preserved in the [inspection note](../../01_working/raw-notes/RN-20261213-152727-ea-implementation-reference-inspection.md), with URLs, access date and blob SHAs. They document the demo structure and the curated causal Failure Model; they do not validate the complete operating flow. This inspection is distinct from the fictional equipment walkthrough and from any future effectiveness test.

## AI-EA and human EA: intended division of work

The [capacity rationale](../../01_working/raw-notes/RN-20261213-153010-ea-scarcity-and-delegation-rationale.md) is the author’s assessment that human EA capacity remains scarce and that competing for the same people is not the preferred primary response. The division below is therefore motivated by using scarce expertise differently, rather than assuming enough humans can review every project. The job-market assessment is recorded as the author’s statement, not independently verified market evidence; hiring is not ruled out.

The [author’s role clarification](../../01_working/raw-notes/RN-20261213-152911-ai-ea-routine-guidance-human-focus.md) assigns ordinary reviews and project advice to AI-EA. Human EA focuses on updating the intent embedded in the PE platform and providing direct support to high-risk projects. Design guidance therefore includes routine guidance delivered by AI-EA, not a requirement for humans to personally perform every review.

Read the connected flow below as work of the EA capability, with this division across AI and people. The preceding knowledge structures supply context for routine guidance. The source does not establish tested AI review quality or delegate risk acceptance authority. Nor does it impose mandatory human approval on every routine recommendation.

A candidate constraint is now more specific: recognizing which cases need human involvement, while keeping the intent and knowledge used by AI-EA and Platform current. Sampling apparently low-risk cases was already proposed in the walkthrough; its cadence and the escalation policy remain open. No detailed organizational design is required to continue this flow-level account.

## Connected flow

The following is a reading sequence, not a set of delivery gates. AI-EA provides routine review and project advice throughout the flow. Human EA concentrates on evolving platform-embedded intent and directly supporting high-risk projects. Human specialist attention is not assumed to grow in proportion to the number of ideas or implementations produced by AI.

| PO connection | How the work proceeds | What AI changes in the proposed model | Possible next bottleneck — interpretation |
| --- | --- | --- | --- |
| Before and across PO initiatives | Human EA maintains architectural direction and its knowledge basis. PE embeds reusable EA intent into platform services and standard paths. Keep the aspirational graph, risk graph, practical guide and implementation/operations knowledge distinguishable. | AI-EA can use durable knowledge to deliver routine guidance across projects rather than requiring a human EA consultation for each one. | Currency and consistency of intent, knowledge and the platform; deciding what belongs in a common mechanism versus local business design. |
| PO discovers an opportunity and frames why to change | AI-EA overlays information states and architectural concerns onto the PO’s Value Stream, identifies missing evidence and advises on assumptions that need confirmation. | Routine architectural advice can accompany discovery earlier and across more candidates. | Access to unrecorded practices and agreement on business meanings. Absence of a reservation record is not proof of availability. |
| PO expands and experiments with options | AI-EA searches existing capabilities, advises on reuse conditions and exposes capability gaps. An AI assistant may also suggest source combinations from a recorded data need or flag acquisition questions. Relevant owners confirm conditions; EA is not assigned ownership of all data preparation. | More candidate approaches can receive routine advice without proportionally increasing human EA review time. Operational changes can remain sufficient. | Confirming current availability, access, meanings and business fit, and arranging acquisition when needed. Ownership is not assumed to be EA’s. Finding a notification service does not provide the missing business decision about whether an item can be lent. |
| PO narrows options and tests the value hypothesis | AI-EA uses the Architecture Knowledge Graph for direction, the EA Failure Model for review perspectives, and the design guide and failure knowledge for concrete questions and advice. Keep consequences and evidence certainty separate. | Ordinary architecture reviews and advice are conducted by AI-EA, not merely preprocessed for mandatory human re-review. | Review quality and escalation accuracy. False alerts consume human capacity; missed high-risk cases bypass needed support. Low-risk sampling is a proposed feedback mechanism, not a fixed policy. |
| A high-risk option needs deeper work | Human EA directly supports the project with the relevant specialists, investigating consequential assumptions and guiding a feasible design. Return changed costs, timing and guardrails to the PO. | Routine delegation is intended to free scarce human expertise for difficult cases and intent updates. | Human specialist capacity and evidence needed for the difficult judgment. Target Architecture generation is still a separate future possibility, not an established AI-EA capability here. |
| PO and developers agree through concrete behavior and build | Developers use platform services and standard paths embodying EA intent. AI-EA provides routine guidance on fit and deviations; human support focuses on consequential issues. Practical design balances desired architecture with other requirements and constraints. | Rapid development can use reusable architectural decisions and receive guidance without waiting for human EA on every ordinary design choice. | Whether the platform fits the actual need, exception handling and avoiding universal rules derived from one business context. Demo and user-acceptance limits identified in the PO flow still apply. |
| PO iterates through demos and implementation changes | AI-EA reviews actual changes against intent and recorded assumptions, investigates possible drift and routes consequential issues to the appropriate people. | Routine review can cover accumulated changes across more projects. | Triage and confirmation of findings: a code defect, changed business premise and stale decision record require different responses. Critical constraints remain enforced at change/execution time; weekly review is only an example cadence. |
| PO measures outcomes and redraws the Value Stream | AI-EA helps surface cross-project patterns. Human EA judges implications for intent and reusable guidance with the relevant specialists; PE updates platform mechanisms where appropriate. | A project’s learning can inform routine advice elsewhere through maintained knowledge and platform capabilities. | Evidence for causal conclusions, the scope of generalization and capacity to update the shared basis. One failure does not automatically justify a new standard. |

The proposed cycle is: human architectural judgment and experience → maintained knowledge and platform-embedded intent → routine AI-EA guidance → selected human intervention and observed project outcomes → revised knowledge, intent and platform capabilities. This is an organizational learning proposal, not a measured autonomous learning capability.

## Data-need assistance and ownership boundary

The [inventory clarification](../../01_working/raw-notes/RN-20261213-153330-inventory-data-suggestions-and-ownership-boundary.md) supplies a concrete PO interaction: record a data need, and AI may suggest combinations of existing sources or identify a need to investigate data acquisition. This is a useful possibility rather than an assured service. It does not require the assistant to be AI-EA specifically.

EA is not assigned ownership of preparing all data, catalogs or acquisition paths. Candidate discovery and architectural advice are distinct from maintaining sources or delivering integrations. Those responsibilities remain open and should not be silently added to the EA flow. A search miss means no suitable candidate was found within the available information, not that the data does not exist.

## Return paths to the PO and the next initiative

PO retains the question of why an improvement is worth pursuing and which outcome to test. AI-EA supplies ordinary architectural guidance on how it could work under the relevant constraints; human EA directly supports high-risk cases. Feasibility findings can change which option to test, its cost, timing or guardrails. During implementation, a divergence can mean a code defect or a changed business assumption; the response is not predetermined. After use, PO revisits whether the intended outcome occurred, while EA also asks which assumption should be reconsidered in other initiatives.

The learning destinations remain distinct: a local implementation fix and regression test; operational evidence and instrumentation; design guidance; a candidate failure-model update; or a reusable platform mechanism. Record unresolved causes as unresolved. Check the consequences of a new standard rather than assuming standardization itself is success.

## Source map

- [EA intent and design guidance](../../01_working/raw-notes/RN-20261213-151219-ea-intent-platform-design-guidance.md), Original wording: subsequent author clarification of the organizing role relationship.

- Scene 00: [Prepare architectural knowledge before an initiative](../../01_working/raw-notes/RN-20261213-150645-ea-repository-preparation.md), Original excerpt.
- Scene 01: [Overlay business state and information on the Value Stream](../../01_working/raw-notes/RN-20261213-150646-ea-state-and-information.md), Original excerpt.
- Scene 02: [Check the conditions of existing asset reuse](../../01_working/raw-notes/RN-20261213-150646-ea-existing-asset-fit.md), Original excerpt.
- Scene 03: [Select investigations from success conditions and risk hypotheses](../../01_working/raw-notes/RN-20261213-150646-ea-risk-led-investigation.md), Original excerpt.
- Scene 04: [Turn architectural assumptions into answerable questions](../../01_working/raw-notes/RN-20261213-150646-ea-assumptions-and-evidence.md), Original excerpt.
- Scene 05: [Review an explicit design with unresolved assumptions](../../01_working/raw-notes/RN-20261213-150646-ea-joint-design-judgment.md), Original excerpt.
- Scene 06: [Encode reusable decisions without fixing local business rules](../../01_working/raw-notes/RN-20261213-150646-ea-platform-boundaries.md), Original excerpt.
- Scene 07: [Inspect implementation drift and sample low-risk assessments](../../01_working/raw-notes/RN-20261213-150646-ea-implementation-drift.md), Original excerpt.
- Scene 08: [Return evidence to the appropriate knowledge and platform assets](../../01_working/raw-notes/RN-20261213-150646-ea-learning-across-initiatives.md), Original excerpt.

The [supplied Japanese source](../../docs/project/sources/2026-12-13-ea-architecture-walkthrough.ja.md) retains its wording. Only its two local navigation links were adjusted to the filenames already used in this repository. The introduction, PO/EA comparison table, facilitator prompts and references remain in that source. Detailed role assignments are context for the example, not a newly selected team topology.

## Learning question and expected signal

For one shared-service improvement, does AI-EA handling routine review and advice reduce human routine-review effort while the remaining decision delay concentrates in confirming evidence and escalating consequential uncertainties? A signal would be less human routine-review effort alongside a larger share of remaining delay in those activities, without poorer identification of consequential assumptions. Poor retrieval, excessive ungrounded findings or no such shift would challenge the claim.

## Planned activity

Possible future activity: trace one bounded improvement, separating initial search effort, evidence-collection waits, discussion and rework, and inspect missed assumptions as well as flagged ones. A comparison would need reasonably comparable scope and record quality. No method or trial has been selected; this proposal does not initiate a validation project.

## Actual activity and result

Read the supplied fictional walkthrough, captured its nine scenes and connected them to the existing PO Analysis. Subsequently recorded the author’s implementation/PoC experience and inspected three introductory files in the two named GitHub repositories, as scoped above. No operational measurements, participants, timed comparison or completed experiment for the bottleneck claim were examined. Result: not tested. No independent effectiveness or counterevidence search was performed.

## Limits and next disposition

Unknowns include catalog freshness, access, AI review quality, false alerts, missed escalations, expertise availability and organizational authority. The proposed bottlenecks may coexist rather than move in a fixed order. Precise staffing and record stewardship remain deferred under the author’s scope instruction. The next discussion can refine the connected flow; validation disposition remains not decided. No Artifact, standard or production implementation is adopted.
