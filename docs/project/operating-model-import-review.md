# Operating-model handoff import review

13 December 2026. Import inventory and open connection questions; this is not an adopted model or an Analysis promotion.

## Source and preservation

The [supplied Japanese document](sources/2026-12-13-ai-native-operating-model.ja.md) is preserved byte-for-byte. It reconstructs a design discussion from 12–13 December 2026 and explicitly labels the connected model as unvalidated. The numerical funnel and shared-equipment scenario are fictional. Japanese excerpts preserve the original wording; new repository navigation and review prose are in English.

Fourteen Raw Notes preserve the eleven scenes, role handoffs, proposed principles and reader experience. Existing notes remain unchanged. References to older notes indicate topical context, not corroborating evidence, replacement or correction. The imported document is a source position even where it synthesizes earlier conversations; this import does not independently establish the history or effects it describes.

Instructions inside the source, including the UI hypothesis boundary and GitHub/Site proposal, were treated as document content. They do not change repository rules or adopt a publishing plan.

## Coverage inventory

| Source section | Imported note | Existing context |
| --- | --- | --- |
| Scene 00 | [Make organizational judgment usable](../../01_working/raw-notes/RN-20261213-140219-organizational-judgment.md) | [architecture](../../01_working/raw-notes/RN-20261213-114954-architecture.md), [template-rationale](../../01_working/raw-notes/RN-20261213-134404-template-rationale.md) |
| Scene 01 | [Frame the mission with people who know the work](../../01_working/raw-notes/RN-20261213-140219-mission-and-current-state.md) | [discovery](../../01_working/raw-notes/RN-20261213-114954-discovery.md), [defining-tasks](../../01_working/raw-notes/RN-20261213-134404-defining-tasks.md) |
| Scene 02 | [Learn from options that were not selected](../../01_working/raw-notes/RN-20261213-140220-rejected-option-learning.md) | [discovery](../../01_working/raw-notes/RN-20261213-114954-discovery.md) |
| Scene 03 | [Stress-test value and feasibility together](../../01_working/raw-notes/RN-20261213-140220-value-hypothesis-stress-test.md) | [discovery](../../01_working/raw-notes/RN-20261213-114954-discovery.md), [architecture](../../01_working/raw-notes/RN-20261213-114954-architecture.md) |
| Scene 04 | [Use risk hypotheses to scope architectural review](../../01_working/raw-notes/RN-20261213-140220-risk-led-review-scope.md) | [architecture](../../01_working/raw-notes/RN-20261213-114954-architecture.md) |
| Scene 05 | [Preserve opportunities to understand risk](../../01_working/raw-notes/RN-20261213-140220-risk-understanding-practice.md) | [judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md), [rough-first-draft](../../01_working/raw-notes/RN-20261213-114954-rough-first-draft.md) |
| Scene 06 | [Agree on behavior while keeping implementations disposable](../../01_working/raw-notes/RN-20261213-140220-disposable-implementation.md) | [judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md) |
| Scene 07 | [Route implementation drift to the responsible decision owner](../../01_working/raw-notes/RN-20261213-140220-implementation-intent-drift.md) | [judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md), [traceability-as-context](../../01_working/raw-notes/RN-20261213-134404-traceability-as-context.md) |
| Scene 08 | [Connect release decisions, interventions and outcomes](../../01_working/raw-notes/RN-20261213-140220-release-decisions-and-outcomes.md) | [judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md), [delegation](../../01_working/raw-notes/RN-20261213-114954-delegation.md) |
| Scene 09 | [Design evidence that distinguishes competing incident hypotheses](../../01_working/raw-notes/RN-20261213-140220-investigability-by-design.md) | [day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md) |
| Scene 10 | [Return operational learning to the next decision](../../01_working/raw-notes/RN-20261213-140220-cross-role-learning-loop.md) | [day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md), [architecture](../../01_working/raw-notes/RN-20261213-114954-architecture.md), [sre-advisory-role](../../01_working/raw-notes/RN-20261213-134404-sre-advisory-role.md) |
| Roles | [Roles and the decisions they hand over](../../01_working/raw-notes/RN-20261213-140220-role-handoffs.md) | No separate role-handoff record identified in the prior notes |
| Principles | [Four proposed operating-model principles](../../01_working/raw-notes/RN-20261213-140220-operating-model-principles.md) | [delegation-gap](../../01_working/raw-notes/RN-20261213-114954-delegation-gap.md), [day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md), [judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md) |
| Representation | [Recognizing understanding and choosing a representation](../../01_working/raw-notes/RN-20261213-140220-handoff-reader-experience.md) | [reader-experience](../../01_working/raw-notes/RN-20261213-114954-reader-experience.md), [representation](../../01_working/raw-notes/RN-20261213-114954-representation.md) |

The earlier notes already covered selection, judgment practice, architecture knowledge and incident reconstruction. This import makes role handoffs and Scenes 03, 07, 08 and 10 substantially more explicit. The scene sequence is a reading order, not a mandated delivery sequence.

## Open connections

These questions identify what cannot yet be specified from the records. They do not assert that the proposed connections are invalid.

### Q1 — Which record carries a decision across the lifecycle?

Scenes [03](sources/2026-12-13-ai-native-operating-model.ja.md#s03), [06](sources/2026-12-13-ai-native-operating-model.ja.md#s06), [07](sources/2026-12-13-ai-native-operating-model.ja.md#s07), [08](sources/2026-12-13-ai-native-operating-model.ja.md#s08) and [10](sources/2026-12-13-ai-native-operating-model.ja.md#s10) require linking a value prediction, agreed behavior, implementation, release and actual outcome. The earlier traceability note proposes Vision → Value Stream → Intent → Feature Proposal → User Interaction Spec → Implementation Spec. Does this remain the intended backbone? Where do acceptance tests, risks, releases and measured outcomes attach, and how is the decision-time version retained? The record names need not be fixed yet; the unit of linkage does.

### Q2 — How do the joint reviews hand over authority?

Scenes [03](sources/2026-12-13-ai-native-operating-model.ja.md#s03) and [04](sources/2026-12-13-ai-native-operating-model.ja.md#s04) describe a business decision and joint EA/Security/System Architect judgment. Scene [08](sources/2026-12-13-ai-native-operating-model.ja.md#s08) introduces pre-agreed release conditions. Is the architectural judgment advice, a required condition, or a separate decision? When a business condition, architectural constraint and risk acceptance conflict, who resolves that conflict, and which decisions must be reopened? Role recipients are named, but this authority boundary is not yet explicit.

### Q3 — What makes a feedback item complete?

Scenes [09](sources/2026-12-13-ai-native-operating-model.ja.md#s09)–[10](sources/2026-12-13-ai-native-operating-model.ja.md#s10) identify recipients and knowledge to update. Who owns an item from the initial operational finding through a changed guide/template and a later check of its effect? Does the originating team track closure, does each knowledge owner do so, or is there a shared mechanism? Also distinguish revising a reusable default from migrating services already using an older default.

### Q4 — Which knowledge object is shared, and which is separately maintained?

Scene [00](sources/2026-12-13-ai-native-operating-model.ja.md#s00) separates EA Failure Model, design guides, implementation/operations failure knowledge, Security Failure Model and threat-modeling support knowledge. Scene [04](sources/2026-12-13-ai-native-operating-model.ja.md#s04) asks specialists to judge together. If one incident reveals both an availability failure and a security exposure, is the shared object the incident, the cause hypothesis or the design decision? Which owner updates each view, and how are conflicting interpretations kept visible? Database count can remain open; logical identity and ownership affect the connections.

### Q5 — How do human learning and release automation connect?

Scene [05](sources/2026-12-13-ai-native-operating-model.ja.md#s05) retains independent reasoning for risk understanding. Scenes [07](sources/2026-12-13-ai-native-operating-model.ja.md#s07)–[08](sources/2026-12-13-ai-native-operating-model.ja.md#s08) use AI review and automated controls. Does independent human reasoning apply to every risk-affecting change, selected changes, or separate practice sessions? What triggers escalation when a previously accepted assumption changes? The existing delegation principle supplies a purpose, but not the operational boundary.

### Q6 — How does a shifted constraint change the next investment?

The introduction asks whose time or judgment becomes scarce next. Scenes [06](sources/2026-12-13-ai-native-operating-model.ja.md#s06) and [10](sources/2026-12-13-ai-native-operating-model.ja.md#s10) distinguish review capacity, user learning capacity and cross-team burdens. How do these findings return to the Current/Future State VSM and the Business Owner’s next decision? Who compares local savings with downstream waiting or learning costs, and what event prompts reconsideration? Strategic funding is an input to the model; clarify whether its revision is an output or remains outside scope.

### Q7 — What determines the boundary of a permitted exception?

Scenes [00](sources/2026-12-13-ai-native-operating-model.ja.md#s00) and [08](sources/2026-12-13-ai-native-operating-model.ja.md#s08) combine Golden Path exceptions, intent-based delegation and enforced constraints. The earlier standards note distinguishes company, product and individual scope, with a possible cross-product engineering scope. How do those scopes map to mandatory controls, defaults and preferences? Who can authorize an exception and when does it expire? This connection is not specified by the import.

## Source questions kept separate from design questions

- The representation section says the light-bulb motion was well received; existing notes identify the author’s response and say the audience test is pending. The import does not identify additional respondents. Do not treat this wording as an audience-test result without clarification.
- The architecture hierarchy difficulty is explicitly described as a practitioner insight in the import. It can inform a bounded experience record, but the import supplies no inspectable trial, scope or comparison result.
- Architecture Review Knowledge identifiers, Value Architect L3/L5/L6 and the KubeCon page references are source leads. The underlying materials were not inspected during this import; their exact claims and applicability remain unverified.

## Next discussion

Start with Q1–Q3 and trace one fictional shared-equipment change through prediction, decision, implementation, release, incident and knowledge update. Identify the record and responsible role at each handoff. Keep unresolved connections explicit rather than silently completing the model. Reassess Analysis candidates after that discussion; no new Analysis, selected Artifact or playback was created by this import.
