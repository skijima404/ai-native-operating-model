---
id: HYP-20261213-163624-development-delivery-flow
type: hypothesis_episode
status: proposed
tags:
- delivery
- operations
- evidence
- learning
knowledge_basis:
- recorded_statement
- reasoned_synthesis
approach: not_selected
result: not_tested
disposition: not_decided
skip_reason: Scene-level Raw Notes already preserve bounded source passages; an additional
  extraction-only Observation would duplicate them. This draft explicitly labels inferred
  effects and constraints as untested.
relations:
- type: derived_from
  target: RN-20261213-163623-development-distinct-stop-conditions
- type: derived_from
  target: RN-20261213-163623-development-design-investigation-evidence
- type: derived_from
  target: RN-20261213-163623-development-hypothesis-branches
- type: derived_from
  target: RN-20261213-163623-development-ci-evidence-and-ai-review
- type: derived_from
  target: RN-20261213-163624-development-green-tests-and-escalation
- type: derived_from
  target: RN-20261213-163624-development-deployment-and-activation
- type: derived_from
  target: RN-20261213-163624-development-rollback-and-business-recovery
- type: derived_from
  target: RN-20261213-163624-development-operational-handoff
- type: references
  target: OBS-20261213-145610-po-connected-flow
- type: references
  target: HYP-20261213-150646-ea-alongside-po
- type: references
  target: HYP-20261213-155429-pe-intent-to-platform-flow
- type: references
  target: HYP-20261213-161527-security-risk-and-judgment-flow
- type: references
  target: HYP-20261213-163624-ops-day2-learning-flow
- type: derived_from
  target: RN-20261213-164229-user-confirmed-delivery-and-release-separation
- type: derived_from
  target: RN-20261213-164417-co-design-agreement-and-delivery-workflow
- type: derived_from
  target: RN-20261213-164713-machine-readable-agreement-and-readiness
- type: derived_from
  target: RN-20261213-165115-future-operating-manual-kpis-and-persona-tests
---
# Development, QA and CI/CD: connect human agreement to machine-readable readiness

## Scope and claim

Human agreement and technical progression are designed together. Machine-readable readiness connects the decision about a particular change to what agents and CI/CD may do next. CI/CD carries evidence and acts within established conditions; it does not substitute for the agreement itself. Working claim: in a bounded workflow, AI-speed implementation and evidence-producing CI can reduce routine execution effort while changed assumptions and approval-scope questions become the next constraint. This is untested; green tests do not establish permission to merge, activate or expand a trial.

## User confirmation and the deployment boundary

The [author’s clarification](../../01_working/raw-notes/RN-20261213-164229-user-confirmed-delivery-and-release-separation.md) limits the operational-delivery portion of this account to changes that have passed user confirmation and are judged suitable for operation. Preview/experimental deployments used to obtain agreement are distinct from this production delivery candidate. User confirmation does not remove the other technical, security and operational conditions.

The frequency and batch size of user agreement remain open. Do not infer that every AI-generated change can immediately proceed to operational deployment or that continuous integration implies continuous user acceptance.

Use explicit working terms: deployment places a version in a target environment; release/activation makes agreed behavior available to the intended users. Blue/green is a possible mechanism for preparing a parallel version and later switching traffic, supported by the limited source check in the clarification note. It is not selected as the universal mechanism and does not determine whether or when users agree. Existing distinctions among trial scope, wider rollout and recovery still apply.

## Co-design agreement and technical progression

The [author’s follow-up](../../01_working/raw-notes/RN-20261213-164417-co-design-agreement-and-delivery-workflow.md) states that human agreement and branches, environments and deployment processes must be designed together. Agreement is not necessarily a gate added at the end of a predetermined technical pipeline.

One candidate arrangement is: implement and demonstrate on a branch → obtain user agreement → merge into main when the other required checks are satisfied → deploy and release within the applicable conditions. This is a possible strategy, not an adopted branching rule. It must retain the connection between the version/behavior confirmed and the change subsequently advanced.

Human confirmation cadence and batch size, branch lifetime, environment availability and post-confirmation changes are connected design choices. Blue/green addresses a deployment/traffic boundary, not these choices by itself. Merge, deployment and release remain distinct; user agreement is not a substitute for required technical or risk conditions. The earlier sequence describes states to distinguish, not a mandated pipeline topology.

## Machine-readable readiness

The [author’s clarification](../../01_working/raw-notes/RN-20261213-164713-machine-readable-agreement-and-readiness.md) requires agreement state and other readiness conditions to be machine-readable because AI participates in the workflow. Human decision-making and technical progression need an explicit representation connecting them; no concrete schema is selected yet.

As a design implication, readiness should be interpretable for a particular next action, change/version and scope, with decision/evidence references and unresolved or invalidated conditions distinguishable. User agreement, technical acceptance, merge eligibility, operational readiness and rollout authority are related but not interchangeable. These are candidate semantics, not an adopted list of fields or mandatory gates.

Machine readability does not make AI the source of human agreement. Nor is a readiness record by itself the execution-time enforcement of a constraint. Changes after confirmation may require reassessing readiness; the invalidation policy remains open. This completes the link from human agreement through recorded state to agent/CI action without selecting an implementation.

## Early operating manual, KPIs and persona exploration

The [author’s preference](../../01_working/raw-notes/RN-20261213-165115-future-operating-manual-kpis-and-persona-tests.md) is to clarify the future operating manual alongside KPIs in advance and carry this through AI Persona Testing. This strengthens the initial handoff: describe the intended outcome and future work, then explore scenarios before relying only on completed software for feedback.

A candidate use is to let personas walk through the proposed responsibilities, handoffs and exceptions, surfacing assumptions to revise or test with people. The source does not settle whether this is text-based, prototype-based or a combination, nor its precise timing relative to implementation. The manual remains revisable as learning arrives.

Persona completion does not establish human agreement, operational readiness or KPI achievement. Record simulated findings as such and keep them distinct from later user observations and measured outcomes. The existing user-confirmation boundary remains in place; no new mandatory readiness gate is introduced.

## Connected flow

These are related activities, not mandatory sequential gates: automated checks and AI review can run throughout branch iteration. User-agreement cadence, batch size and the exact technical workflow remain design choices. The table follows the candidate branch-until-agreement arrangement to make their relationship concrete.

| How the work proceeds | What AI changes in the proposal | Possible next bottleneck — interpretation |
| --- | --- | --- |
| 1. Clarify the PO’s purpose, KPIs and a provisional future operating manual, including business behavior, guardrails and acceptance intent. Use AI Persona Tests to explore the proposed work; include EA/Security assumptions and evidence needed for later investigation. | Agents can work from explicit intent and constraints, while persona simulations can surface questions about the proposed work before or alongside prototypes. The PE Golden Path supports later implementation. | Making agreement and evidence conditions precise enough for machine action; some required information is outside application control. |
| 2. Co-design human confirmation with branches, preview environments and progression rules. Define what it means to be ready for the next action without selecting a schema yet. | Work can continue between human interactions when the permitted scope is explicit. | Confirmation cadence and batch size versus branch/environment lifetime and integration effort. |
| 3. Implement alternatives on branches and demonstrate them in isolated environments. Keep predictions, observations, agreed behavior and rejected reasons even when code is discarded. | Coding agents and AI Persona Tests can make more alternatives available for human review. | Human demo/evaluation capacity and maintainability under repeated rebuilding. Preview deployment is not operational deployment. |
| 4. QA defines meaningful expected behavior; CI runs repeatable checks and records evidence. AI reviews changes against intent, risks and prior defects. | Verification and review can continue while people are away. | Coverage, grounded findings and deciding what requires human rejudgment. An AI low-risk rating cannot override a mandatory failed check. |
| 5. Users and responsible decision-makers confirm the actual behavior and conditions. Record the agreement and other readiness state in machine-readable form, tied to the relevant change/version and scope. | Agents can use explicit state to determine the allowed next action instead of guessing agreement from prose or silence. | Human understanding and turnaround, plus keeping the state valid as implementation changes. The exact fields and decision rights remain unspecified. |
| 6. In the candidate strategy, keep unconfirmed work on its branch; merge into main after user agreement and the other applicable checks. If changes affect the agreement, reassess before advancing. | Previously authorized integration work can proceed from valid readiness and evidence. | Preserving correspondence between what was confirmed and what is merged, including relevant changes during integration. Merge readiness is not release readiness. |
| 7. Take a user-confirmed candidate judged suitable for operation and deploy within the permitted environment/scope. Separately release or activate it for the intended users when the relevant conditions hold. | Authorized technical steps can be automated; blue/green is one possible separation of preparation and traffic cutover. | Operational readiness, release timing and users’ capacity to absorb changes. Neither placement in main nor deployment automatically authorizes activation or expansion. |
| 8. Rehearse technical rollback, business recovery and restart. Hand Ops the actual version, activation scope/time, decision basis, evidence paths and recovery conditions. | Prepared context can support later AI-assisted reconstruction. | Whether an unfamiliar on-call person can use the evidence, and effects such as delivered notifications that a code rollback cannot undo. |

## Candidate progression and readiness meanings

One possible path is: branch implementation + preview + repeated QA/CI/AI review → user agreement recorded for the relevant behavior/version → merge under applicable conditions → deployment of an operationally suitable candidate → release/activation within its agreed scope → evidence-bearing handoff to Ops.

This is a discussion model, not an adopted branching strategy. Agreement may concern a coherent set of changes rather than every commit. Confirmation frequency and post-confirmation change handling remain unresolved.

The following are distinctions to preserve when designing readiness, not a schema or a mandatory list of approval gates:

| Readiness meaning | What it can establish | What it does not establish by itself |
| --- | --- | --- |
| User agreement | The relevant people agreed to specified behavior and conditions for an identified scope/version. | Technical correctness, operational suitability or unrestricted rollout authority. |
| Merge readiness | The change satisfies the chosen integration policy and required evidence. | That all downstream deployment or activation conditions are met. |
| Operational deployment readiness | The user-confirmed candidate satisfies applicable conditions for placement in the target environment. | That users should immediately receive the changed behavior. |
| Release/activation readiness | Conditions permit enabling the behavior for the defined users/scope. | Permission to expand beyond that scope or ignore later invalidating changes. |

Unknown, unmet and invalidated conditions need to remain distinguishable from met conditions. Links to decisions and evidence, their relevant version/scope and reasons for reassessment connect human judgment to the machine-readable state. Recording readiness does not itself enforce runtime constraints, and the machine-readable status is not a substitute for the underlying judgment.

## Interfaces and retained learning

PO supplies purpose, behavior and acceptance intent; EA/AI-EA supplies design guidance and assumption review; PE supplies paths, environments and enforcement; Security supplies risk assumptions and review connections. Developers and QA make test expectations and implementation evidence concrete. None of these interfaces makes validation fixtures production assets.

The handoff to Ops contains the deployed version and configuration, activation scope/time, accepted assumptions, evidence paths, recovery conditions and the prediction/intervention history. A blind reconstruction exercise is proposed to check usability. The observation that nothing went wrong cannot by itself classify the original risk prediction as false when an intervention may have prevented the outcome.

## Learning question and expected signal

For one bounded change, can the workflow progress automatically within established conditions while reliably stopping when mandatory evidence is missing or a relevant assumption changes? Expected signal: less manual execution with correct scope boundaries and usable escalation evidence. Wrong advancement, unsupported risk ratings or unmanageable review findings would challenge the proposal.

## Possible activity

A future scenario exercise could include an ordinary confirmed change, missing agreement or acceptance evidence, a version changed after confirmation and a recipient change hidden by incomplete test data. Record advancement decisions, escaped assumptions and human resolution effort. No approach or exercise has been selected.

## Knowledge basis and source map

Recorded statements are the eight scenes below. Reasoned synthesis connects them to the preceding flows and identifies candidate bottlenecks. The supplied scenarios, results and roles are illustrative, not observed behavior.

- Scene 00: [Distinguish the decisions that stop different kinds of progress](../../01_working/raw-notes/RN-20261213-163623-development-distinct-stop-conditions.md), Original excerpt.
- Scene 01: [Plan incident reconstruction evidence before implementation](../../01_working/raw-notes/RN-20261213-163623-development-design-investigation-evidence.md), Original excerpt.
- Scene 02: [Keep learning when discarding hypothesis branches](../../01_working/raw-notes/RN-20261213-163623-development-hypothesis-branches.md), Original excerpt.
- Scene 03: [Combine reproducible CI checks with AI review findings](../../01_working/raw-notes/RN-20261213-163623-development-ci-evidence-and-ai-review.md), Original excerpt.
- Scene 04: [Escalate changed assumptions even when tests pass](../../01_working/raw-notes/RN-20261213-163624-development-green-tests-and-escalation.md), Original excerpt.
- Scene 05: [Separate deployment, activation and expanded rollout](../../01_working/raw-notes/RN-20261213-163624-development-deployment-and-activation.md), Original excerpt.
- Scene 06: [Rehearse technical rollback and business recovery separately](../../01_working/raw-notes/RN-20261213-163624-development-rollback-and-business-recovery.md), Original excerpt.
- Scene 07: [Hand over versions, assumptions, evidence and recovery conditions](../../01_working/raw-notes/RN-20261213-163624-development-operational-handoff.md), Original excerpt.

[Supplied source](../../docs/project/sources/2026-12-13-development-cicd-walkthrough.ja.md): wording retained and local navigation normalized. The other half of this handoff is the [Ops flow](HYP-20261213-163624-ops-day2-learning-flow.md).

## Actual activity and result

Read the supplied fictional walkthrough, captured its eight scenes and organized the proposed flow with explicit links to the other roles. A subsequent author clarification and limited AWS terminology check establish the intended delivery boundary and an example mechanism; neither tests effectiveness. No deployment, investigation, recovery, interview, exercise or external effectiveness study was performed. Result: not tested.

## Limits and next disposition

AI effectiveness, effort reduction and the predicted constraint shift are unverified. Authority and automation boundaries in the example are not universal production policy. No mandatory review cadence, tooling or organizational design is adopted. Disposition remains not decided. This is a proposed Analysis, not an accepted Artifact or an authorization to act on production systems.
