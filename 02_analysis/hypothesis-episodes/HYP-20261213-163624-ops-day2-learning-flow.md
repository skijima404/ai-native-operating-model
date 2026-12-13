---
id: HYP-20261213-163624-ops-day2-learning-flow
type: hypothesis_episode
status: proposed
tags:
- delivery
- operations
- evidence
- learning
knowledge_basis:
- recorded_statement
- external_research
- reasoned_synthesis
approach: not_selected
result: not_tested
disposition: not_decided
skip_reason: Scene-level Raw Notes already preserve bounded source passages; an additional
  extraction-only Observation would duplicate them. This draft explicitly labels inferred
  effects and constraints as untested.
relations:
- type: derived_from
  target: RN-20261213-163624-operations-investigability-before-development
- type: derived_from
  target: RN-20261213-163624-operations-context-and-evidence
- type: derived_from
  target: RN-20261213-163624-operations-interpret-outcome-signals
- type: derived_from
  target: RN-20261213-163624-operations-bounded-case-reconstruction
- type: derived_from
  target: RN-20261213-163624-operations-claim-gate
- type: derived_from
  target: RN-20261213-163624-operations-recovery-and-causal-validation
- type: derived_from
  target: RN-20261213-163624-operations-feedback-to-responsible-work
- type: derived_from
  target: RN-20261213-163624-operations-next-investigation-learning
- type: references
  target: OBS-20261213-145610-po-connected-flow
- type: references
  target: HYP-20261213-150646-ea-alongside-po
- type: references
  target: HYP-20261213-155429-pe-intent-to-platform-flow
- type: references
  target: HYP-20261213-161527-security-risk-and-judgment-flow
- type: references
  target: HYP-20261213-163624-development-delivery-flow
- type: derived_from
  target: RN-20261213-134404-sre-advisory-role
- type: references
  target: RN-20261213-164713-machine-readable-agreement-and-readiness
- type: derived_from
  target: RN-20261213-170010-kubecon-platform-agent-reference-inspection
- type: derived_from
  target: RN-20261213-170417-ea-pe-convergence-of-operational-workflows
- type: derived_from
  target: RN-20261213-170809-security-standards-from-shared-operating-architecture
---
# Ops and Day 2: converge on an evidence-grounded operational path

## Scope and claim

The author’s direction is to converge operational procedures through EA and PE on a common evidence-grounded approach and build security standards on that architecture. Operations therefore begins as a design input, not only after release. Investigability is the explicit ability to distinguish competing explanations using evidence, treated here as a perspective within Observability. Working claim: for a bounded incident-like case, maintained context and AI-assisted evidence gathering can reduce search effort while missing evidence and justified causal interpretation become the next constraint. This remains untested.

## Development handoff and the starting point of operations

The proposed Development flow hands over the version actually deployed and activated, scope and timing, business purpose and KPIs, the agreed operating behavior, residual-risk conditions, evidence paths, recovery preparations and owners. The [machine-readable readiness requirement](../../01_working/raw-notes/RN-20261213-164713-machine-readable-agreement-and-readiness.md) makes prior decisions inspectable; operational evidence can still show that their assumptions have changed. A recorded earlier agreement is not a perpetual authorization for new scope, restart or rollout.

The [earlier SRE proposal](../../01_working/raw-notes/RN-20261213-134404-sre-advisory-role.md) asks whether a design change could eliminate recurring operational work before deciding how to automate it. This extends the loop back into development rather than limiting SRE’s role to faster incident handling. It remains a proposed advisory role, not a demonstrated reduction in work.

## Converge operational procedures through EA and PE

The [author’s direction](../../01_working/raw-notes/RN-20261213-170417-ea-pe-convergence-of-operational-workflows.md) is to design the whole model so operational workflows converge on this approach, using EA and PE rather than allowing each team’s procedures to fragment.

Within the existing role model, EA expresses the architectural intent and design guidance for a consistent operational path. PE makes that path usable through shared discovery/context capabilities, source-aware interfaces, access enforcement, evidence-linked outputs and reusable procedural guidance. Ops/SRE tests whether the path supports real investigation and recovery, then returns gaps to the responsible work. These responsibilities elaborate the direction without claiming a new detailed ownership model.

The common path covers identifying the subject, discovering permitted sources, retrieving scoped evidence, bounding conclusions, deciding the next action and recording outcomes. Service-specific procedures and source-specific meanings still need representation. Operational convergence is not yet a decision to consolidate every data source or runbook into one physical system.

A resulting candidate bottleneck is moving existing services and procedures onto the shared path and keeping exceptions meaningful. Publishing a new standard or API alone does not establish convergence. How migration, support and exceptions are handled remains open; no automatic remediation authority is inferred.

## Security standards grounded in the shared architecture

The [author’s follow-up](../../01_working/raw-notes/RN-20261213-170809-security-standards-from-shared-operating-architecture.md) directs that security standards be developed on the basis of this shared operational architecture. Operational convergence through EA/PE and security standardization therefore belong to the same design.

Potential subjects include identity/delegation, source access, traceable evidence, the distinction between investigation and corrective-action authority, and decision/outcome records. These are candidate areas from the preceding architecture, not an adopted control list. Existing security principles and other obligations are not displaced. Implementation should connect standards to platform enforcement and verification where appropriate; detailed controls, exceptions and rollout remain undecided.

This direction is a cross-flow input to Security and PE, not evidence that a standard has already been implemented or validated.

## Connected flow

The rows describe one cycle from shared architecture to learning. Operational procedures converge on a common progression while source-specific semantics and service-specific procedures remain explicit. Recovery and investigation can proceed in parallel; the sequence does not require urgent recovery to wait for causal proof.

| How the work proceeds | What AI changes in the proposal | Possible next bottleneck — interpretation |
| --- | --- | --- |
| 1. EA expresses the common operational intent; PE makes it a usable path. Build security standards on that architecture and connect appropriate requirements to platform verification/enforcement. | Agents and people can use a consistent discovery, evidence and decision path rather than independently reconstructing procedures for each service. | Adoption by existing services, exceptions, migration effort and keeping architectural intent, standards and platform behavior aligned. |
| 2. Before development, SRE asks what recurring work could be eliminated and what evidence would distinguish likely explanations. Development, PE and the field roles prepare the relevant records. | Past investigation knowledge can inform design questions and generated instrumentation/tests. | Identifying evidence that actually discriminates between explanations, especially business events outside the application. |
| 3. Maintain prepared Context: relationships, owners, historical versions, source meanings and discovery indexes. Apply source-specific authorization before live queries. | AI can identify valid queries within a permitted scope rather than repeatedly searching all live data. | Context currency, semantic alignment, permissions and reconstructing the actual historical state. A catalog entry is not incident evidence. |
| 4. Receive the actual operational handoff and read business and technical signals together. Check population, missingness, time window and the status of trial/rollout conditions. | AI can help scope relevant services and records while retaining links to earlier decisions. | Comparable measurements and missing business data. Earlier readiness does not establish that the same conditions still hold. |
| 5. Resolve the affected subject, discover what each source can answer, retrieve scoped live Evidence, and align identifiers, versions and time windows. | AI can perform and connect more of the routine investigative work through the common path. | Missing evidence and mismatched event meanings. A recorded acknowledgment is not necessarily when someone first read the message. |
| 6. Present the question, scope, evidence trail, confirmed/provisional conclusions, next responsibility and recovery checks. Stop claims that lack sufficient support. | AI can produce an auditable investigation result and a focused next question. | Reliable claim boundaries and additional investigation. Correlated symptoms alone do not establish cause, and investigating permission does not authorize a corrective change. |
| 7. Recover within the applicable authority while continuing causal investigation. Preserve records, reconcile incomplete work, use fallback procedures and check restart conditions. | Automated preparation can reduce retrieval and comparison work around recovery decisions. | Business priority, residual uncertainty and irreversible effects. Service restoration, return to normal work and causal proof are distinct states. |
| 8. Retain the investigation path and return confirmed findings or evidence gaps to PO, Development/QA, EA, PE, Security and the relevant evaluation work. Check a different case and improve the next design. | Reusable context and source paths can help the next agent/operator and expose recurring issues. | Generalization, knowledge maintenance and delivery of improvements to existing consumers. Stored records alone do not demonstrate organizational learning. |

## The operational cycle and its cross-role connections

The common progression is: prepared context and permitted procedures → scoped evidence gathering → evidence-bounded recommendation → action within the appropriate authority → recovery verification and retained investigation path → updated design, knowledge, standards or platform capability.

PO supplies business outcomes, operating behavior and conditions for judging the trial; actual results return to the value hypothesis and next opportunity. Development supplies the deployed/activated version and evidence-bearing handoff, and receives implementation and regression needs. EA uses recurring findings to reconsider guidance and intent. PE makes the operational path usable and carries improvements to new and existing services. Security defines standards grounded in the shared architecture and revisits changed risk assumptions with the Risk Owner. Ops/SRE tests whether the path can reconstruct actual cases and whether design changes can remove recurring work.

These connections identify where learning goes, not an assignment of all data ownership to EA, PE or SRE. A common operational path does not require one universal runbook, one physical database or a specific vendor stack. Security control details, migration and exception rules remain open.

## Inspected platform-agent reference

The author supplied the KubeCon deck as the intended image for this investigation approach. The [inspection record](../../01_working/raw-notes/RN-20261213-170010-kubecon-platform-agent-reference-inspection.md) identifies the source, file hash, page locations, inspected diagrams and limits. External research here means direct inspection of that presentation, not independent operational validation.

The prepared Context includes graph relationships and discovery indexes/caches that constrain which metrics, labels, logs or guidance are meaningful for the scoped question. Information sources retain their own discovery semantics and access checks before live queries. A common tool interface does not by itself align their meanings or establish authorization.

The operational sequence is: identify the affected subject → discover what the permitted sources can answer → retrieve live evidence → align identities and time windows → form an evidence-bounded recommendation. The output joins the question, incident scope, evidence trail, confirmed/provisional conclusions, next responsibility and recovery checks. Investigation permission and corrective-action authority remain distinct.

The reference depicts a controlled demonstration progressing from symptom confirmation to a supported causal chain. Its displayed recovery confirmation is still pending. The deck therefore supplies a concrete implementation reference for the reasoning boundary, not evidence that this repository’s exercise, recovery or effectiveness test has been completed. No specific graph database, MCP layout or tool stack is adopted.

## Context, evidence and the boundary of a claim

Maintain **context** before an incident: service identity, owners, dependencies, historical configuration, metric meanings and investigation locations. Retrieve **evidence** for the scoped event: the relevant version/time window, business records and telemetry. Context helps locate evidence; neither a catalog entry nor a remembered failure pattern establishes the cause of the current event.

For each conclusion, distinguish confirmed facts, unresolved explanations and the next evidence needed. This is the proposed Claim Gate. Missing records become a measurement requirement for a later trial rather than a reason to manufacture a confident explanation.

## Recovery, evidence and knowledge boundaries

The source’s four-second notification delivery is one fictional interval. With the phone-request timestamp missing, the total interval from request cannot be calculated for that case. Its relationship to the fictional aggregate 26-minute percentile requires separate checks. No cause is predetermined.

The Claim Gate is the proposed practice of stopping a conclusion and exposing what is missing. The inspected deck depicts a controlled demonstration of such a boundary; this repository has not reproduced it or established reliable model behavior in operation. Case-level implementation/operations knowledge is retained first; recurring conditions need examination before entering EA or Security knowledge. SRE and platform involvement do not assign ownership of every business data source to them.

## Return findings to the work that can change

| Finding or remaining question | Destination and next learning opportunity |
| --- | --- |
| Business measurement is missing, or waiting has shifted | PO and field teams revise measurement, the operating manual or the value hypothesis and check the next trial. |
| A concrete behavior fails under reproducible conditions | Development and QA repair it and retain a regression scenario. |
| A previously accepted risk assumption has changed | Security and the Risk Owner reassess the applicable conditions. |
| The same design assumption is missed across cases | EA examines its guidance and failure knowledge; human EA considers whether intent needs revision. |
| Shared traceability or investigation support is inadequate | PE improves common capabilities, including the path for existing consumers. |
| AI makes unsupported claims or misses evidence | SRE and the relevant AI evaluation role improve the investigation/evaluation approach and test on a new case. |

These are conditional destinations, not findings established in the fictional example. Preserve implementation/operations cases with their conditions first; examine repeated structure before promoting a lesson into organization-wide guidance. The result should help the next on-call person investigate and the next PO/team ask a better question before building.

## Learning question and expected signal

For a different bounded case given to an unfamiliar on-call person and AI, does prepared context reduce search time while preserving accurate statements of what is and is not established? Expected signal: faster identification of owner and historical configuration, explicit evidence gaps, and new evidence addressing a prior omission. Unsupported conclusions or faster search without usable reconstruction would challenge the benefit.

## Possible activity

A future blind exercise could compare search effort, unsupported conclusions and evidence completeness across suitably comparable cases. Any synthetic outcomes must remain labeled as exercise results. No method, trial or exhaustive research has been selected.

## Knowledge basis and source map

Recorded statements are the eight scenes below and the earlier SRE advisory proposal cited above. Reasoned synthesis connects them to the preceding flows and identifies candidate bottlenecks. The supplied scenarios, results and roles are illustrative, not observed behavior.

- Scene 00: [Design evidence that distinguishes competing explanations](../../01_working/raw-notes/RN-20261213-163624-operations-investigability-before-development.md), Original excerpt.
- Scene 01: [Maintain investigation context and retrieve scoped event evidence](../../01_working/raw-notes/RN-20261213-163624-operations-context-and-evidence.md), Original excerpt.
- Scene 02: [Interpret aggregate outcomes without assuming individual causes](../../01_working/raw-notes/RN-20261213-163624-operations-interpret-outcome-signals.md), Original excerpt.
- Scene 03: [Reconstruct one case with time and identity boundaries](../../01_working/raw-notes/RN-20261213-163624-operations-bounded-case-reconstruction.md), Original excerpt.
- Scene 04: [Stop claims at the boundary of available evidence](../../01_working/raw-notes/RN-20261213-163624-operations-claim-gate.md), Original excerpt.
- Scene 05: [Separate recovery from causal validation and rollout judgment](../../01_working/raw-notes/RN-20261213-163624-operations-recovery-and-causal-validation.md), Original excerpt.
- Scene 06: [Return findings to the relevant work and test the changes](../../01_working/raw-notes/RN-20261213-163624-operations-feedback-to-responsible-work.md), Original excerpt.
- Scene 07: [Check whether the next investigator and team benefit](../../01_working/raw-notes/RN-20261213-163624-operations-next-investigation-learning.md), Original excerpt.

[Supplied source](../../docs/project/sources/2026-12-13-ops-day2-walkthrough.ja.md): wording retained and local navigation normalized. The other half of this handoff is the [Development flow](HYP-20261213-163624-development-delivery-flow.md).

The KubeCon presentation originally appeared only as a source lead. It has now been supplied and inspected; the linked inspection record above preserves page-specific findings and limitations. The older source notes remain unchanged as capture history.

## Actual activity and result

Read the supplied fictional walkthrough, captured its eight scenes and organized the proposed flow with explicit links to the other roles. Subsequently inspected the supplied KubeCon presentation, including selected diagrams and recorded demo output, and incorporated the bounded findings above. No deployment, reproduced investigation, recovery, interview, exercise or external effectiveness study was performed. Result: not tested.

## Limits and next disposition

AI effectiveness, effort reduction and the predicted constraint shift are unverified. Authority and automation boundaries in the example are not universal production policy. The common operational direction is recorded, but detailed review cadence, tooling, security controls, migration policy and organizational assignments are not selected. Disposition remains not decided. This is a proposed Analysis, not an accepted Artifact or an authorization to act on production systems.
