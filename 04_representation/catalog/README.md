# Role-based use-case catalog

**Working inventory · 13 December 2026 · 26 shared cases · 10 role views**

This is a planning inventory for the personal exploration, not a selected operating model or a new playback. The four initial PO stories and nine role stories are included. Eleven cases now have a visual prototype; 13 remain working concepts and two remain validation proposals. A visual prototype demonstrates a narrative, not a working AI integration or a measured benefit. All goals below are intended outcomes. Fictional examples remain fictional.

Use the role views to find cases, then follow a stable case ID. “Lead view” means a useful reading entry, not exclusive accountability or decision authority. A person may hold several roles. Phase labels support navigation; they do not prescribe a sequential lifecycle.

[Structured catalog](catalog.json) · [Extraction basis and limits](../../02_analysis/observations/OBS-20261213-210145-role-use-case-inventory.md) · [Existing PO overview](../roles/po.html) · [Representation home](../README.md)

## Status and reading conventions

- **Visual prototype**: a fictional picture story is available; this is not a working AI integration.
- **Working concept**: a recorded proposal or source-grounded candidate, awaiting further design.
- **Validation proposal**: a suggested check; no completed test or result is recorded.
- An explicitly marked **editorial AI application** fills in how AI might support a source that primarily describes human work. It is a candidate for discussion, not a newly discovered source claim.
- Handoffs name the next person and useful material. The organizational question exposes the local process decision still needed.

## Initial four picture stories

| Case | Story | Intended change |
|---|---|---|
| [UC-001](#uc-001) | [Explore more ideas and shortlist candidates](../discovery/index.html) | Use scarce human-test slots on more promising candidates. |
| [UC-002](#uc-002) | [Connect evidence to the people who know](../connecting-evidence/index.html) | Find whose knowledge is missing before changing the work. |
| [UC-003](#uc-003) | [Challenge the plan together](../stress-testing/index.html) | Expose contradictions and early blockers before committing to a trial. |
| [UC-004](#uc-004) | [Agree through a working prototype](../po-agreement/index.html) | Agree on business behavior and exceptions using something people can try. |

Additional perspectives: [Nine role picture stories](../role-stories/README.md), including the facilitator and field-staff views of UC-002 and UC-004.

## Role views

### Business Owner / Decision Maker

Set success conditions and decide whether to continue, change direction or stop.

| Participation | Cases |
|---|---|
| Lead view | [UC-003 · Challenge the plan together](#uc-003)<br>[UC-005 · Frame the mission and Value Stream](#uc-005)<br>[UC-008 · Define value, guardrails and a learning date](#uc-008)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024) |
| Collaborating view | [UC-007 · Compare operational and software changes](#uc-007)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013) |

### Champion / Value Architect

Support the purpose and convene the people needed to resolve open questions; sponsorship and facilitation may be separate roles.

| Participation | Cases |
|---|---|
| Lead view | [UC-002 · Connect evidence to the people who know](#uc-002)<br>[UC-003 · Challenge the plan together](#uc-003)<br>[UC-005 · Frame the mission and Value Stream](#uc-005) |
| Collaborating view | [UC-006 · Reconstruct where work waits](#uc-006) |

### Product Management / Product Owner

Choose value hypotheses, experiments and acceptance conditions across the Value Stream.

| Participation | Cases |
|---|---|
| Lead view | [UC-001 · Explore more ideas and shortlist candidates](#uc-001)<br>[UC-002 · Connect evidence to the people who know](#uc-002)<br>[UC-003 · Challenge the plan together](#uc-003)<br>[UC-004 · Agree through a working prototype](#uc-004)<br>[UC-005 · Frame the mission and Value Stream](#uc-005)<br>[UC-006 · Reconstruct where work waits](#uc-006)<br>[UC-007 · Compare operational and software changes](#uc-007)<br>[UC-008 · Define value, guardrails and a learning date](#uc-008)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-019 · Revise personas using prediction–observation gaps](#uc-019) |
| Collaborating view | [UC-009 · Find existing capabilities and their limits](#uc-009)<br>[UC-010 · Scope architecture review from risk hypotheses](#uc-010)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013)<br>[UC-014 · Review a release and preserve its outcome](#uc-014)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-021 · Check whether a fresh agent can take over](#uc-021)<br>[UC-022 · Retrieve intent when generating and checking change](#uc-022)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024) |

### Field staff / Users

Explain actual work and exceptions, and test whether the proposed behavior works in context.

| Participation | Cases |
|---|---|
| Lead view | [UC-004 · Agree through a working prototype](#uc-004)<br>[UC-006 · Reconstruct where work waits](#uc-006)<br>[UC-018 · Redraw the Value Stream after change](#uc-018) |
| Collaborating view | [UC-001 · Explore more ideas and shortlist candidates](#uc-001)<br>[UC-002 · Connect evidence to the people who know](#uc-002)<br>[UC-003 · Challenge the plan together](#uc-003)<br>[UC-005 · Frame the mission and Value Stream](#uc-005)<br>[UC-007 · Compare operational and software changes](#uc-007)<br>[UC-008 · Define value, guardrails and a learning date](#uc-008)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-019 · Revise personas using prediction–observation gaps](#uc-019) |

### Enterprise Architect

Connect strategic intent, feasibility, structural risks and reusable organizational decisions.

| Participation | Cases |
|---|---|
| Lead view | [UC-009 · Find existing capabilities and their limits](#uc-009)<br>[UC-010 · Scope architecture review from risk hypotheses](#uc-010)<br>[UC-012 · Make architectural decisions usable through Golden Paths](#uc-012)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013)<br>[UC-017 · Return operational learning to the next team](#uc-017) |
| Collaborating view | [UC-003 · Challenge the plan together](#uc-003)<br>[UC-007 · Compare operational and software changes](#uc-007)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-023 · Distinguish the scope of rules for AI work](#uc-023)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024) |

### Solution / System Architect

Keep structure, quality requirements and operability consistent.

| Participation | Cases |
|---|---|
| Lead view | [UC-010 · Scope architecture review from risk hypotheses](#uc-010)<br>[UC-011 · Challenge a human-authored threat model](#uc-011)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013)<br>[UC-015 · Design evidence before an incident](#uc-015)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024)<br>[UC-026 · Check whether people recognize a changed risk](#uc-026) |
| Collaborating view | [UC-003 · Challenge the plan together](#uc-003)<br>[UC-004 · Agree through a working prototype](#uc-004)<br>[UC-009 · Find existing capabilities and their limits](#uc-009)<br>[UC-012 · Make architectural decisions usable through Golden Paths](#uc-012)<br>[UC-016 · Investigate with context and live evidence](#uc-016)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-020 · Remove recurring operational work through design](#uc-020)<br>[UC-021 · Check whether a fresh agent can take over](#uc-021)<br>[UC-022 · Retrieve intent when generating and checking change](#uc-022)<br>[UC-025 · Run a blind incident reconstruction](#uc-025) |

### Security / Risk Owner

Specialists support analysis; the authorized risk owner decides on residual exposure. These are distinct responsibilities.

| Participation | Cases |
|---|---|
| Lead view | [UC-011 · Challenge a human-authored threat model](#uc-011)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024)<br>[UC-026 · Check whether people recognize a changed risk](#uc-026) |
| Collaborating view | [UC-003 · Challenge the plan together](#uc-003)<br>[UC-007 · Compare operational and software changes](#uc-007)<br>[UC-010 · Scope architecture review from risk hypotheses](#uc-010)<br>[UC-012 · Make architectural decisions usable through Golden Paths](#uc-012)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013)<br>[UC-014 · Review a release and preserve its outcome](#uc-014)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-023 · Distinguish the scope of rules for AI work](#uc-023) |

### Platform Team

Make reusable decisions available through Golden Paths, context and enforced constraints.

| Participation | Cases |
|---|---|
| Lead view | [UC-012 · Make architectural decisions usable through Golden Paths](#uc-012)<br>[UC-014 · Review a release and preserve its outcome](#uc-014)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-021 · Check whether a fresh agent can take over](#uc-021)<br>[UC-023 · Distinguish the scope of rules for AI work](#uc-023) |
| Collaborating view | [UC-004 · Agree through a working prototype](#uc-004)<br>[UC-009 · Find existing capabilities and their limits](#uc-009)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013)<br>[UC-015 · Design evidence before an incident](#uc-015)<br>[UC-016 · Investigate with context and live evidence](#uc-016)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-020 · Remove recurring operational work through design](#uc-020)<br>[UC-022 · Retrieve intent when generating and checking change](#uc-022)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024)<br>[UC-025 · Run a blind incident reconstruction](#uc-025) |

### Developer / QA

Implement and verify agreed behavior, preserve learning and provide change evidence.

| Participation | Cases |
|---|---|
| Lead view | [UC-004 · Agree through a working prototype](#uc-004)<br>[UC-014 · Review a release and preserve its outcome](#uc-014)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-021 · Check whether a fresh agent can take over](#uc-021)<br>[UC-022 · Retrieve intent when generating and checking change](#uc-022) |
| Collaborating view | [UC-001 · Explore more ideas and shortlist candidates](#uc-001)<br>[UC-011 · Challenge a human-authored threat model](#uc-011)<br>[UC-012 · Make architectural decisions usable through Golden Paths](#uc-012)<br>[UC-013 · Detect cumulative drift and route the decision](#uc-013)<br>[UC-015 · Design evidence before an incident](#uc-015)<br>[UC-016 · Investigate with context and live evidence](#uc-016)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-019 · Revise personas using prediction–observation gaps](#uc-019)<br>[UC-020 · Remove recurring operational work through design](#uc-020)<br>[UC-023 · Distinguish the scope of rules for AI work](#uc-023)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024)<br>[UC-025 · Run a blind incident reconstruction](#uc-025)<br>[UC-026 · Check whether people recognize a changed risk](#uc-026) |

### SRE / Operations

Investigate and recover services, and return evidence and design feedback.

| Participation | Cases |
|---|---|
| Lead view | [UC-014 · Review a release and preserve its outcome](#uc-014)<br>[UC-015 · Design evidence before an incident](#uc-015)<br>[UC-016 · Investigate with context and live evidence](#uc-016)<br>[UC-017 · Return operational learning to the next team](#uc-017)<br>[UC-020 · Remove recurring operational work through design](#uc-020)<br>[UC-025 · Run a blind incident reconstruction](#uc-025) |
| Collaborating view | [UC-012 · Make architectural decisions usable through Golden Paths](#uc-012)<br>[UC-018 · Redraw the Value Stream after change](#uc-018)<br>[UC-024 · Choose delegation while preserving judgment](#uc-024) |

## Shared case records

<a id="uc-001"></a>
### UC-001 · Explore more ideas and shortlist candidates

**Visual prototype · Discover**

**Lead views:** Product Management / Product Owner. **With:** Field staff / Users, Developer / QA.

- **Goal:** Use scarce human-test slots on more promising candidates.
- **AI support:** Retrieve forgotten signals, expand options, run preliminary experiments and simulate persona scenarios.
- **Human judgment:** Choose what to test with people; simulation is not a user observation.
- **Handoff:** PO → field staff: shortlisted candidates, predictions and questions.
- **Organization must decide:** Who maintains personas, and who allocates real-user access?
- **Existing story:** [Open prototype](../../04_representation/discovery/index.html).

**Sources:** [RN-20261213-143746-repository-to-human-test-flow](../../01_working/raw-notes/RN-20261213-143746-repository-to-human-test-flow.md) · [RN-20261213-195005-discovery-main-story-filtering](../../01_working/raw-notes/RN-20261213-195005-discovery-main-story-filtering.md) · [RN-20261213-194018-discovery-bulb-prototype](../../01_working/raw-notes/RN-20261213-194018-discovery-bulb-prototype.md).

**Related cases:** [UC-002](#uc-002) · [UC-007](#uc-007) · [UC-019](#uc-019).

<a id="uc-002"></a>
### UC-002 · Connect evidence to the people who know

**Visual prototype · Discover**

**Lead views:** Product Management / Product Owner, Champion / Value Architect. **With:** Field staff / Users.

- **Goal:** Find whose knowledge is missing before changing the work.
- **AI support:** Link records and discrepancies to relevant owners or participants; keep unresolved gaps visible.
- **Human judgment:** Distinguish record absence from real-world absence; decide whom to consult and whom to include in a decision.
- **Handoff:** PO / facilitator → field staff and record owners: specific questions; findings return to the workflow.
- **Organization must decide:** Who can access each source, and when is an interview sufficient versus participation in the decision?
- **Existing story:** [Open prototype](../../04_representation/connecting-evidence/index.html).

**Sources:** [RN-20261213-142434-po-missing-participants-and-evidence](../../01_working/raw-notes/RN-20261213-142434-po-missing-participants-and-evidence.md) · [RN-20261213-195231-connecting-evidence-prototype](../../01_working/raw-notes/RN-20261213-195231-connecting-evidence-prototype.md).

**Related cases:** [UC-005](#uc-005) · [UC-006](#uc-006) · [UC-003](#uc-003).

<a id="uc-003"></a>
### UC-003 · Challenge the plan together

**Visual prototype · Plan**

**Lead views:** Product Management / Product Owner, Champion / Value Architect, Business Owner / Decision Maker. **With:** Field staff / Users, Enterprise Architect, Solution / System Architect, Security / Risk Owner.

- **Goal:** Expose contradictions and early blockers before committing to a trial.
- **AI support:** Identify one cross-field contradiction and one early stopper, with the relevant plan statements, then stop.
- **Human judgment:** Discuss remedies and decide trial, revision, hold or stop; set pause conditions.
- **Handoff:** Decision maker → PO and delivery participants: revised scope, conditions and next action.
- **Organization must decide:** Who can change scope, accept a tradeoff or pause the trial?
- **Existing story:** [Open prototype](../../04_representation/stress-testing/index.html).

**Sources:** [RN-20261213-140220-value-hypothesis-stress-test](../../01_working/raw-notes/RN-20261213-140220-value-hypothesis-stress-test.md) · [RN-20261213-142434-po-value-hypothesis-guardrails](../../01_working/raw-notes/RN-20261213-142434-po-value-hypothesis-guardrails.md) · [RN-20261213-195825-stress-testing-prototype](../../01_working/raw-notes/RN-20261213-195825-stress-testing-prototype.md).

**Related cases:** [UC-008](#uc-008) · [UC-009](#uc-009) · [UC-010](#uc-010) · [UC-004](#uc-004).

<a id="uc-004"></a>
### UC-004 · Agree through a working prototype

**Visual prototype · Agree**

**Lead views:** Product Management / Product Owner, Field staff / Users, Developer / QA. **With:** Solution / System Architect, Platform Team.

- **Goal:** Agree on business behavior and exceptions using something people can try.
- **AI support:** Build and revise a disposable prototype; draft the agreement and acceptance examples.
- **Human judgment:** Surface exceptions, agree behavior and check the resulting record; choose implementation independently.
- **Handoff:** PO / users → developers and QA: behavior, exception owner, acceptance examples and measurement needs.
- **Organization must decide:** What counts as agreement, who confirms it, and what survives discarded code?
- **Existing story:** [Open prototype](../../04_representation/po-agreement/index.html).

**Sources:** [RN-20261213-140220-disposable-implementation](../../01_working/raw-notes/RN-20261213-140220-disposable-implementation.md) · [RN-20261213-142434-po-po-development-handoff](../../01_working/raw-notes/RN-20261213-142434-po-po-development-handoff.md) · [RN-20261213-190804-po-agreement-prototype](../../01_working/raw-notes/RN-20261213-190804-po-agreement-prototype.md).

**Related cases:** [UC-022](#uc-022) · [UC-013](#uc-013) · [UC-014](#uc-014).

<a id="uc-005"></a>
### UC-005 · Frame the mission and Value Stream

**Visual prototype · Frame**

**Lead views:** Business Owner / Decision Maker, Product Management / Product Owner, Champion / Value Architect. **With:** Field staff / Users.

- **Goal:** Define whose outcome matters and the boundary of improvement.
- **AI support:** Help retrieve and organize available intent and work records; the source assigns framing to people.
- **Human judgment:** Choose success conditions and scope beyond an application boundary; name what is outside this decision.
- **Handoff:** Business owner / field staff → PO: mission, boundaries and constraints.
- **Organization must decide:** Who owns this Value Stream, and which decisions can its improvement team make?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Existing story:** [Open prototype](../../04_representation/role-stories/business-owner.html).

**Sources:** [RN-20261213-140219-mission-and-current-state](../../01_working/raw-notes/RN-20261213-140219-mission-and-current-state.md) · [RN-20261213-142434-po-value-stream-boundary](../../01_working/raw-notes/RN-20261213-142434-po-value-stream-boundary.md) · [RN-20261213-141351-value-stream-assigned-improvement-team](../../01_working/raw-notes/RN-20261213-141351-value-stream-assigned-improvement-team.md) · [RN-20261213-134404-defining-tasks](../../01_working/raw-notes/RN-20261213-134404-defining-tasks.md).

**Related cases:** [UC-006](#uc-006) · [UC-007](#uc-007).

<a id="uc-006"></a>
### UC-006 · Reconstruct where work waits

**Working concept · Discover**

**Lead views:** Product Management / Product Owner, Field staff / Users. **With:** Champion / Value Architect.

- **Goal:** Locate waiting in the actual flow without treating one example as a general result.
- **AI support:** Align available timestamps, aggregate comparable intervals and separate missing records.
- **Human judgment:** Interpret what each event means and verify whether the apparent bottleneck recurs.
- **Handoff:** Field staff / PO → improvement discussion: Current State VSM, waiting intervals and evidence gaps.
- **Organization must decide:** Which event definitions, identifiers and missing-data rules make records comparable?

**Sources:** [RN-20261213-142434-po-current-state-waiting](../../01_working/raw-notes/RN-20261213-142434-po-current-state-waiting.md).

**Related cases:** [UC-002](#uc-002) · [UC-018](#uc-018).

<a id="uc-007"></a>
### UC-007 · Compare operational and software changes

**Working concept · Discover**

**Lead views:** Product Management / Product Owner. **With:** Field staff / Users, Enterprise Architect, Security / Risk Owner, Business Owner / Decision Maker.

- **Goal:** Choose an improvement mechanism proportionate to the problem.
- **AI support:** Help develop alternatives and find related existing functions and owners.
- **Human judgment:** Compare operational changes, reuse and new integration; stopping after a successful operational change is possible.
- **Handoff:** PO / EA → decision maker and trial team: alternatives, assumptions and adoption conditions.
- **Organization must decide:** Can the team change operating rules, or only commission software?

**Sources:** [RN-20261213-142434-po-alternative-improvement-mechanisms](../../01_working/raw-notes/RN-20261213-142434-po-alternative-improvement-mechanisms.md).

**Related cases:** [UC-009](#uc-009) · [UC-003](#uc-003).

<a id="uc-008"></a>
### UC-008 · Define value, guardrails and a learning date

**Working concept · Plan**

**Lead views:** Product Management / Product Owner, Business Owner / Decision Maker. **With:** Field staff / Users.

- **Goal:** Make success and unacceptable side effects judgeable.
- **AI support:** Help organize metric definitions and expose missing evidence; people define value and guardrails.
- **Human judgment:** Choose baseline, target, timing, side-effect measures and interruption conditions.
- **Handoff:** PO → trial participants and developers: measurement definitions, records needed and stop conditions.
- **Organization must decide:** Who measures outcomes, checks sparse data and has authority to stop?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Sources:** [RN-20261213-142434-po-value-hypothesis-guardrails](../../01_working/raw-notes/RN-20261213-142434-po-value-hypothesis-guardrails.md).

**Related cases:** [UC-003](#uc-003) · [UC-018](#uc-018).

<a id="uc-009"></a>
### UC-009 · Find existing capabilities and their limits

**Working concept · Plan**

**Lead views:** Enterprise Architect. **With:** Product Management / Product Owner, Solution / System Architect, Platform Team.

- **Goal:** Make reuse decisions with owner and lifecycle context.
- **AI support:** Search application portfolios and data catalogs for capabilities, owners and retirement plans.
- **Human judgment:** Verify fitness, availability, operating constraints and remaining capability gaps with owners.
- **Handoff:** EA → PO / solution architect: reusable assets, limits, contacts and unresolved assumptions.
- **Organization must decide:** Are catalogs current, and can owners verify capacity and lifecycle commitments?

**Sources:** [RN-20261213-114954-architecture](../../01_working/raw-notes/RN-20261213-114954-architecture.md) · [RN-20261213-140220-value-hypothesis-stress-test](../../01_working/raw-notes/RN-20261213-140220-value-hypothesis-stress-test.md) · [RN-20261213-142434-po-alternative-improvement-mechanisms](../../01_working/raw-notes/RN-20261213-142434-po-alternative-improvement-mechanisms.md).

**Related cases:** [UC-010](#uc-010) · [UC-012](#uc-012).

<a id="uc-010"></a>
### UC-010 · Scope architecture review from risk hypotheses

**Visual prototype · Design**

**Lead views:** Enterprise Architect, Solution / System Architect. **With:** Security / Risk Owner, Product Management / Product Owner.

- **Goal:** Spend review effort on threats to the success conditions while checking low-risk misses.
- **AI support:** Support traversal from success conditions through failure hypotheses to design guidance and evidence requests.
- **Human judgment:** Set provisional assumptions, obtain business tolerances, jointly judge risks and revisit them in detailed design.
- **Handoff:** EA → solution architect / Security: review scope, assumptions, evidence and recheck conditions.
- **Organization must decide:** Who curates the failure model and samples cases classified as low risk?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Existing story:** [Open prototype](../../04_representation/role-stories/enterprise-architect.html).

**Sources:** [RN-20261213-140220-risk-led-review-scope](../../01_working/raw-notes/RN-20261213-140220-risk-led-review-scope.md) · [RN-20261213-114954-architecture](../../01_working/raw-notes/RN-20261213-114954-architecture.md).

**Related cases:** [UC-011](#uc-011) · [UC-015](#uc-015).

<a id="uc-011"></a>
### UC-011 · Challenge a human-authored threat model

**Visual prototype · Design**

**Lead views:** Security / Risk Owner, Solution / System Architect. **With:** Developer / QA.

- **Goal:** Improve analysis while preserving people's ability to understand accepted risks.
- **AI support:** Compare the team's first analysis with known failures and controls; ask about omissions.
- **Human judgment:** Designers reason first; specialists help revise; an authorized owner decides residual risk.
- **Handoff:** Security / risk owner → designers: controls, rationale and conditions requiring reassessment.
- **Organization must decide:** Who accepts residual risk, and how do designers learn to notice invalid assumptions?

**Existing story:** [Open prototype](../../04_representation/role-stories/security.html).

**Sources:** [RN-20261213-140220-risk-understanding-practice](../../01_working/raw-notes/RN-20261213-140220-risk-understanding-practice.md) · [RN-20261213-114954-judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md).

**Related cases:** [UC-013](#uc-013) · [UC-024](#uc-024) · [UC-026](#uc-026).

<a id="uc-012"></a>
### UC-012 · Make architectural decisions usable through Golden Paths

**Visual prototype · Enable**

**Lead views:** Enterprise Architect, Platform Team. **With:** Solution / System Architect, Developer / QA, SRE / Operations, Security / Risk Owner.

- **Goal:** Reuse justified defaults while keeping an understandable exception path.
- **AI support:** Retrieve relationships from templates to standards, patterns and decision rationale.
- **Human judgment:** Decide what to standardize, preserve distinct knowledge purposes and handle exceptions.
- **Handoff:** EA → Platform → people / agents: templates, APIs, pipelines, constraints and traceable reasons.
- **Organization must decide:** Who maintains defaults, updates context and decides exceptions when the standard does not fit?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Existing story:** [Open prototype](../../04_representation/role-stories/platform.html).

**Sources:** [RN-20261213-140219-organizational-judgment](../../01_working/raw-notes/RN-20261213-140219-organizational-judgment.md) · [RN-20261213-134404-template-rationale](../../01_working/raw-notes/RN-20261213-134404-template-rationale.md).

**Related cases:** [UC-023](#uc-023) · [UC-022](#uc-022) · [UC-017](#uc-017).

<a id="uc-013"></a>
### UC-013 · Detect cumulative drift and route the decision

**Working concept · Build / Review**

**Lead views:** Solution / System Architect, Enterprise Architect. **With:** Product Management / Product Owner, Business Owner / Decision Maker, Security / Risk Owner, Platform Team, Developer / QA.

- **Goal:** Notice when the built system no longer matches relevant decisions.
- **AI support:** Compare code, configuration and IaC with recorded intent; show deltas, evidence, impact and uncertainty.
- **Human judgment:** Judge whether implementation or the decision record needs revision; route to the relevant authority.
- **Handoff:** Review → PO, architects, risk owner or Platform: changed assumptions and a bounded redecision request.
- **Organization must decide:** Which record is current, what triggers review, and who receives each kind of drift?

**Sources:** [RN-20261213-140220-implementation-intent-drift](../../01_working/raw-notes/RN-20261213-140220-implementation-intent-drift.md).

**Related cases:** [UC-003](#uc-003) · [UC-011](#uc-011) · [UC-012](#uc-012).

<a id="uc-014"></a>
### UC-014 · Review a release and preserve its outcome

**Visual prototype · Deliver**

**Lead views:** Developer / QA, SRE / Operations, Platform Team. **With:** Security / Risk Owner, Product Management / Product Owner.

- **Goal:** Choose a release path using evidence, enforceable limits and recovery conditions.
- **AI support:** Review change impact, known failure conditions and recoverability alongside tests and policy checks.
- **Human judgment:** Predefine automatic, staged, human-review and stop conditions; assess results separately from predictions.
- **Handoff:** Delivery team → operations and later reviewers: assessment, interventions, deployed change and actual outcome.
- **Organization must decide:** Which controls are enforced at runtime, and who can intervene or stop?

**Existing story:** [Open prototype](../../04_representation/role-stories/development-qa.html).

**Sources:** [RN-20261213-140220-release-decisions-and-outcomes](../../01_working/raw-notes/RN-20261213-140220-release-decisions-and-outcomes.md).

**Related cases:** [UC-016](#uc-016) · [UC-017](#uc-017).

<a id="uc-015"></a>
### UC-015 · Design evidence before an incident

**Visual prototype · Design / Operate**

**Lead views:** Solution / System Architect, SRE / Operations. **With:** Developer / QA, Platform Team.

- **Goal:** Make competing incident explanations distinguishable.
- **AI support:** Assist exploration of competing causes and the evidence needed to separate them.
- **Human judgment:** Choose required instrumentation, identifiers, histories and permission boundaries.
- **Handoff:** SRE / architect → developers and Platform: instrumentation and context lifecycle requirements.
- **Organization must decide:** Can the incident-time owner, topology, configuration and version be reconstructed?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Existing story:** [Open prototype](../../04_representation/role-stories/solution-architect.html).

**Sources:** [RN-20261213-140220-investigability-by-design](../../01_working/raw-notes/RN-20261213-140220-investigability-by-design.md) · [RN-20261213-114954-day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md).

**Related cases:** [UC-012](#uc-012) · [UC-016](#uc-016) · [UC-025](#uc-025).

<a id="uc-016"></a>
### UC-016 · Investigate with context and live evidence

**Visual prototype · Operate**

**Lead views:** SRE / Operations. **With:** Developer / QA, Solution / System Architect, Platform Team.

- **Goal:** Support recovery and substantiate causes without confusing symptoms with proof.
- **AI support:** Join incident-time telemetry, changes and service context; expose missing evidence and next checks.
- **Human judgment:** Choose recovery action, challenge cause claims and confirm after recovery.
- **Handoff:** Operations → relevant owners: observed facts, hypotheses, verified findings and evidence gaps.
- **Organization must decide:** What can the investigator access, and where must an agent stop for missing evidence or authority?

**Existing story:** [Open prototype](../../04_representation/role-stories/operations-sre.html).

**Sources:** [RN-20261213-140220-investigability-by-design](../../01_working/raw-notes/RN-20261213-140220-investigability-by-design.md) · [RN-20261213-114954-day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md).

**Related cases:** [UC-017](#uc-017) · [UC-018](#uc-018) · [UC-025](#uc-025).

<a id="uc-017"></a>
### UC-017 · Return operational learning to the next team

**Working concept · Learn**

**Lead views:** SRE / Operations, Enterprise Architect, Platform Team, Developer / QA, Security / Risk Owner. **With:** Product Management / Product Owner, Solution / System Architect, Field staff / Users.

- **Goal:** Make verified lessons change future decisions and reusable assets.
- **AI support:** Extract candidate commonalities across incidents and outcomes, retaining decision-time information.
- **Human judgment:** Decide how far a lesson generalizes and who updates each knowledge asset.
- **Handoff:** Operations → PO, EA, Security, QA or Platform: evidence linked to a proposed change and subsequent check.
- **Organization must decide:** Who owns each knowledge update, and how will another team show whether it helped?

**Sources:** [RN-20261213-140220-cross-role-learning-loop](../../01_working/raw-notes/RN-20261213-140220-cross-role-learning-loop.md).

**Related cases:** [UC-012](#uc-012) · [UC-018](#uc-018) · [UC-019](#uc-019) · [UC-020](#uc-020).

<a id="uc-018"></a>
### UC-018 · Redraw the Value Stream after change

**Working concept · Learn**

**Lead views:** Product Management / Product Owner, Field staff / Users, Business Owner / Decision Maker. **With:** SRE / Operations, Developer / QA, Enterprise Architect, Platform Team, Security / Risk Owner.

- **Goal:** Check whether gains moved waiting or burden elsewhere.
- **AI support:** Help align outcomes, shifts and allocation histories for comparison; avoid causal claims from correlation alone.
- **Human judgment:** Assess guardrails and side effects, investigate alternatives and decide further rollout or revision.
- **Handoff:** PO / field staff → next discovery and technical owners: revised VSM, open causes and measurement gaps.
- **Organization must decide:** Are outcomes visible across groups and shifts, including people who absorbed extra work?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Sources:** [RN-20261213-142434-po-redraw-value-stream](../../01_working/raw-notes/RN-20261213-142434-po-redraw-value-stream.md) · [RN-20261213-140220-cross-role-learning-loop](../../01_working/raw-notes/RN-20261213-140220-cross-role-learning-loop.md).

**Related cases:** [UC-005](#uc-005) · [UC-006](#uc-006) · [UC-019](#uc-019).

<a id="uc-019"></a>
### UC-019 · Revise personas using prediction–observation gaps

**Working concept · Learn / Discover**

**Lead views:** Product Management / Product Owner. **With:** Field staff / Users, Developer / QA.

- **Goal:** Improve future selection through explicit feedback rather than fixed simulated personas.
- **AI support:** Compare retained predictions with human observations and help formulate a revised persona hypothesis.
- **Human judgment:** Choose sampling, interpret discrepancies and test revisions on later cases; do not infer error rates from two tests.
- **Handoff:** PO / researchers → next discovery cycle: predictions, observations, old and revised persona versions.
- **Organization must decide:** Who can revise personas, and how will revisions be evaluated beyond the case that prompted them?
- **Presentation scope:** Persona feedback remains in the catalog; rejected-option sampling stays an optional Discovery side story. It is not a fifth main prototype or a mandatory one-of-two allocation.

**Sources:** [RN-20261213-143922-persona-revision-feedback-loop](../../01_working/raw-notes/RN-20261213-143922-persona-revision-feedback-loop.md) · [RN-20261213-142434-po-persona-rejection-test](../../01_working/raw-notes/RN-20261213-142434-po-persona-rejection-test.md) · [RN-20261213-195005-discovery-main-story-filtering](../../01_working/raw-notes/RN-20261213-195005-discovery-main-story-filtering.md).

**Related cases:** [UC-001](#uc-001).

<a id="uc-020"></a>
### UC-020 · Remove recurring operational work through design

**Working concept · Design / Learn**

**Lead views:** SRE / Operations. **With:** Developer / QA, Solution / System Architect, Platform Team.

- **Goal:** Find design changes that remove work before automating the remainder.
- **AI support:** Help compare recurring work and candidate changes; this specific AI role is an editorial extension of the SRE advisory proposal.
- **Human judgment:** SRE and developers choose work to eliminate, then decide which remaining judgments can be delegated.
- **Handoff:** SRE → developers / architects: recurring work, proposed design change and a way to check the remaining burden.
- **Organization must decide:** Can SRE influence design, and who can fund changes that save another team's time?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Sources:** [RN-20261213-134404-sre-advisory-role](../../01_working/raw-notes/RN-20261213-134404-sre-advisory-role.md).

**Related cases:** [UC-015](#uc-015) · [UC-017](#uc-017).

<a id="uc-021"></a>
### UC-021 · Check whether a fresh agent can take over

**Working concept · Handoff check**

**Lead views:** Developer / QA, Platform Team. **With:** Solution / System Architect, Product Management / Product Owner.

- **Goal:** Expose project knowledge that exists only in a returning collaborator's memory.
- **AI support:** A fresh agent explains the project, its role and next step, citing repository files and unknowns.
- **Human judgment:** Review the answers and repair missing or ambiguous durable context.
- **Handoff:** Handoff reviewer → repository maintainers: cited answers and context gaps.
- **Organization must decide:** What must a new collaborator know from the repository alone, and who maintains it?

**Sources:** [RN-20261213-134404-memory-and-handoff](../../01_working/raw-notes/RN-20261213-134404-memory-and-handoff.md).

**Related cases:** [UC-022](#uc-022) · [UC-023](#uc-023).

<a id="uc-022"></a>
### UC-022 · Retrieve intent when generating and checking change

**Working concept · Build / Verify**

**Lead views:** Developer / QA. **With:** Product Management / Product Owner, Solution / System Architect, Platform Team.

- **Goal:** Keep implementation checks connected to intended interactions.
- **AI support:** Follow links from vision and Value Stream through intent, proposal and specifications to generate and check a change.
- **Human judgment:** Confirm the links describe current intent and judge whether the result satisfies the interaction.
- **Handoff:** PO / architect → developer or agent → QA: current intent, constraints and checks linked to the change.
- **Organization must decide:** Which links are authoritative, and how far do they extend into operating instructions?

**Sources:** [RN-20261213-134404-traceability-as-context](../../01_working/raw-notes/RN-20261213-134404-traceability-as-context.md).

**Related cases:** [UC-004](#uc-004) · [UC-013](#uc-013) · [UC-021](#uc-021).

<a id="uc-023"></a>
### UC-023 · Distinguish the scope of rules for AI work

**Working concept · Enable**

**Lead views:** Platform Team. **With:** Enterprise Architect, Developer / QA, Security / Risk Owner.

- **Goal:** Make applicable organizational, product and personal constraints explicit.
- **AI support:** Retrieve applicable rules by scope; this AI behavior is a catalog interpretation of the rule-scoping proposal.
- **Human judgment:** Decide scope, precedence and exceptions; a cross-product professional-practice scope remains open.
- **Handoff:** Rule owners → teams and agents: applicable constraints and unresolved scope questions.
- **Organization must decide:** Which rules apply company-wide, across products, per product or as personal preferences?
- **AI-role basis:** Editorial AI application; the source supports the underlying work, not a completed AI capability.

**Sources:** [RN-20261213-134404-scope-of-standards](../../01_working/raw-notes/RN-20261213-134404-scope-of-standards.md).

**Related cases:** [UC-012](#uc-012) · [UC-024](#uc-024).

<a id="uc-024"></a>
### UC-024 · Choose delegation while preserving judgment

**Working concept · Govern / Learn**

**Lead views:** Security / Risk Owner, Solution / System Architect, Business Owner / Decision Maker. **With:** Enterprise Architect, Product Management / Product Owner, Developer / QA, SRE / Operations, Platform Team.

- **Goal:** Decide what should be delegated separately from what might be technically possible.
- **AI support:** Prepare assessments, alternatives and uncertainty; flag changes for reassessment in the thought experiment.
- **Human judgment:** Set delegation limits with consequences and learning in view; no delegation percentage is a maturity target.
- **Handoff:** Decision owners → teams / Platform: delegation boundaries, escalation and opportunities to practice judgment.
- **Organization must decide:** How will people retain the ability to challenge results and recognize changed conditions?

**Sources:** [RN-20261213-114954-delegation](../../01_working/raw-notes/RN-20261213-114954-delegation.md) · [RN-20261213-114954-delegation-gap](../../01_working/raw-notes/RN-20261213-114954-delegation-gap.md) · [RN-20261213-140220-operating-model-principles](../../01_working/raw-notes/RN-20261213-140220-operating-model-principles.md).

**Related cases:** [UC-011](#uc-011) · [UC-014](#uc-014) · [UC-026](#uc-026).

<a id="uc-025"></a>
### UC-025 · Run a blind incident reconstruction

**Validation proposal · Validation proposal**

**Lead views:** SRE / Operations. **With:** Developer / QA, Solution / System Architect, Platform Team.

- **Goal:** Discover where evidence fails before relying on the investigation process.
- **AI support:** Work with a participant who does not know the cause to reconstruct an incident from available evidence.
- **Human judgment:** Observe where reasoning or evidence fails and decide what to change; no completed result is recorded.
- **Handoff:** Exercise participants → design / Platform owners: missing evidence and investigation paths.
- **Organization must decide:** Who prepares the hidden scenario and records evidence limits without revealing the cause?

**Sources:** [RN-20261213-114954-day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md) · [RN-20261213-140220-investigability-by-design](../../01_working/raw-notes/RN-20261213-140220-investigability-by-design.md).

**Related cases:** [UC-015](#uc-015) · [UC-016](#uc-016).

<a id="uc-026"></a>
### UC-026 · Check whether people recognize a changed risk

**Validation proposal · Validation proposal**

**Lead views:** Security / Risk Owner, Solution / System Architect. **With:** Developer / QA.

- **Goal:** Test whether designers can independently reopen a decision after its assumptions change.
- **AI support:** Provide analysis support in the original process; the later check concerns people's independent judgment.
- **Human judgment:** Use a changed scenario weeks later and inspect recognition and reasoning; the test has not been run.
- **Handoff:** Review facilitator → designers and risk owner: learning gaps and proposed practice changes.
- **Organization must decide:** What must people recognize independently, and how will the exercise avoid giving away the answer?

**Sources:** [RN-20261213-114954-judgment](../../01_working/raw-notes/RN-20261213-114954-judgment.md) · [RN-20261213-140220-risk-understanding-practice](../../01_working/raw-notes/RN-20261213-140220-risk-understanding-practice.md).

**Related cases:** [UC-011](#uc-011) · [UC-024](#uc-024).

## Retained explorations outside the main catalog

- **AI-generated Target Architecture candidates:** explicitly future-facing in [risk-led review scope](../../01_working/raw-notes/RN-20261213-140220-risk-led-review-scope.md). Keep separate from the nearer-term review-support case UC-010.
- **Standard UI as learning material; expert-specific UI or agents:** explicitly raw speculation in [disposable implementation](../../01_working/raw-notes/RN-20261213-140220-disposable-implementation.md). Permissions, business invariants and learning needs require further design before a main case is selected.

## Maintaining the inventory

`catalog.json` is the structured source for the case fields and role memberships shown here. When revising it, update the corresponding README views, preserve existing IDs and source links, and rerun repository checks. Source notes remain authoritative about what was actually proposed; role assignments and related-case links are editorial.

## Coverage and next composition

The inventory covers source scenes 00–10, the detailed PO walkthrough, later prototype clarifications, and the additional notes on standards, template rationale, traceability, fresh-agent handoff and SRE advisory work. General principles and presentation preferences are used as boundaries rather than multiplied into tool cases. The older [delegation playback](../delegation.html) illustrates UC-024 and the threat-modeling discussion; it is separate from the four current picture stories.

A possible later reading path is UC-005 → UC-006 / UC-002 → UC-001 / UC-007 → UC-003 → UC-004 → UC-022 / UC-013 → UC-014 → UC-016 → UC-017 / UC-018. This is an editorial composition candidate, not a selected process. Architecture, Security and Platform work can occur alongside it. A future story should make the transition between cases visible: what is handed over, who can decide, and what comes back from use.

No new role page, public deployment, effectiveness claim or staffing model is selected by this inventory. The next design choice is which cross-role handoffs deserve picture stories; a catalog alone does not settle the operating model.
