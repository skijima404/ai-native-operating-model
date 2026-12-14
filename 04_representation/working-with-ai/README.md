---
id: REP-shared-architecture-ai-interactions
type: representation
status: prototype
tags: [architecture, representation, roles]
relations:
  - type: renders
    target: ART-explanation-and-page-structure
  - type: renders
    target: ART-personal-exploration
  - type: references
    target: OBS-20261213-231349-ai-interaction-benefit-inventory
  - type: references
    target: RN-20261213-231940-shared-architecture-ai-stories
  - type: references
    target: RN-20261213-225938-ea-self-service-benefit
  - type: references
    target: RN-20261213-225938-architect-on-demand-intent-benefit
  - type: references
    target: RN-20261213-230159-self-service-architecture-review-benefit
  - type: references
    target: RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience
  - type: references
    target: RN-20261213-152911-ai-ea-routine-guidance-human-focus
  - type: references
    target: RN-20261213-140220-risk-led-review-scope
  - type: references
    target: RN-20261213-233108-shared-drift-incident-outcome-stories
  - type: references
    target: RN-20261213-234156-complete-role-interactions-and-unify-po-format
  - type: references
    target: RN-20261213-234739-select-threat-modeling-picture-story
  - type: references
    target: RN-20261213-234653-threat-modeling-broader-risk-visualization
  - type: references
    target: RN-20261213-235152-threat-model-technical-risk-emphasis
  - type: references
    target: RN-20261213-235445-capability-composition-and-incident-timeline
  - type: references
    target: RN-20261213-235759-change-impact-dependency-story
entry: intent-on-demand.html
---
# Working with AI · shared format and role-specific benefits

Current coverage: thirteen interaction stories across all ten roles, with 94 main frames and an optional three-frame Discovery branch. Ten stories have paired viewpoints, capability composition has three viewpoints, and Discovery and Stress Testing retain one PO viewpoint. Earlier sections below record the initial architecture composition.

## Initial architecture composition

The [author selected shared pages with parallel benefits](../../01_working/raw-notes/RN-20261213-231940-shared-architecture-ai-stories.md) for the first two reviewed interactions. Each page has seven reader-controlled frames, a common equipment-service scene, changing first-person viewpoints and persistent intended-benefit statements for EA and System Architect. Both role pages link to the same two story URLs with role-specific card titles and benefits.

| Interaction | Shared page | System Architect benefit | EA benefit |
|---|---|---|---|
| WAI-01 | [Find the intent. Keep design moving.](intent-on-demand.html) | Consult Intent when needed and continue design exploration. | Make routine guidance self-service and focus human effort on intent and consequential questions. |
| WAI-02 | [Review the design. Bring the hard questions.](self-service-review.html) | Improve the design first and bring unresolved critical issues to EA. | Use consultation time for important risks and difficult tradeoffs. |

## Source fidelity and composition

The [reviewed inventory](../../02_analysis/observations/OBS-20261213-231349-ai-interaction-benefit-inventory.md#wai-01) preserves the intended benefits. WAI-01 follows a question about linking notifications to decision identity through maintained Intent knowledge, a reasoned answer, local application and an unresolved retention question. WAI-02 follows the design through review knowledge, a phone-hold risk hypothesis, field confirmation, revision and consultation about emergency delay. The retention question, exact dialogue and diagram states are editorial fictional composition, not real observed cases or adopted design rules.

The [knowledge-purpose distinction](../../01_working/raw-notes/RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience.md) remains explicit: the Architecture Knowledge Graph supplies intended direction and reasons; the Failure Model and review guidance support risk questions. Practical design requires judgment alongside these sources. AI does not infer a missing answer as fact, certify the design, accept residual risk, or become a mandatory pre-consultation gate. Human EA support remains available for urgent or unclear concerns. Knowledge maintenance and access are prerequisites, not capabilities proven by this prototype.

The fixed benefit statements say what to aim for; changing first-person statements are fictional role viewpoints, not user testimonials. No waiting-time reduction, quality score or business outcome was measured. The source's contextual account of waiting weeks is not used as a numerical promise.

## Maintenance

Edit [stories.json](stories.json), then run `python3 scripts/build_architecture_interactions.py` and `python3 scripts/build_catalog_pages.py`. Shared CSS and JavaScript are local. Frame data is embedded, so opening the pages does not fetch a JSON file or require a network. A complete text version is available without JavaScript. The shared pages link to both role sections and each other; neither depends on the visitor's entry role or browser history.

This is Working with AI content. The existing role-flow stories, original PO interaction stories and comprehensive catalog remain separate. Current additions are WAI-12, WAI-17 and WAI-18, selected separately below. Other unrendered candidates and the dedicated PO role-flow story remain pending.

## Verification

Checks now cover all 94 main frames across thirteen stories, the optional branch and all role viewpoint panels, previous/next bounds, direct selection, restart, keyboard controls, valid/invalid frame links, initial speaker-icon visibility, embedded data, both role entry routes, local links and repeatable generation. Repository checks validate structure and traceability. Browser visual inspection remains unperformed under the previously encountered local-file URL restriction; no reader test or external publication occurred.

## 13 December 2026 · drift, incident evidence and outcomes

The [production selection](../../01_working/raw-notes/RN-20261213-233108-shared-drift-incident-outcome-stories.md) adds three seven-frame shared stories. The existing accepted presentation Artifacts govern their framing; this does not promote the underlying operating-model proposals or demonstrate their effectiveness.

| Interaction | Shared page | Viewpoints and intended benefits |
|---|---|---|
| WAI-12 | [Small changes. A different promise.](notice-intent-drift.html) | System Architect identifies cumulative design drift; Security brings changed exposure back to human risk judgment. |
| WAI-17 | [Scattered records. One useful picture.](reconstruct-one-incident.html) | Ops chooses the next useful check; Development receives bounded, linked evidence and concrete gaps. |
| WAI-18 | [The average improved. Whose work got harder?](look-beyond-the-average.html) | PO finds shifted waiting and returns to field inquiry; Business Owner judges expansion against outcomes and protected conditions. |

WAI-12 draws on [changing risk assumptions](../../01_working/raw-notes/RN-20261213-161527-security-changing-risk-assumptions.md). Its named-backup revision is an illustrative option, not an adopted design requirement. Security advises; residual-risk acceptance remains with the appropriate Risk Owner.

WAI-17 preserves the [bounded reconstruction](../../01_working/raw-notes/RN-20261213-163624-operations-bounded-case-reconstruction.md): four seconds inside the notification platform, eighteen minutes from allocation to handover, missing request time and unknown actual reading time. It does not infer a root cause or calculate request-to-handover duration. [Recovery and causal investigation](../../01_working/raw-notes/RN-20261213-163624-operations-recovery-and-causal-validation.md) are distinct; [follow-up work](../../01_working/raw-notes/RN-20261213-163624-operations-feedback-to-responsible-work.md) returns to people able to address it.

WAI-18 uses the fictional [shifted-waiting example](../../01_working/raw-notes/RN-20261213-142434-po-redraw-value-stream.md): overall handover 45→18 minutes and night emergency use 15→26 minutes. These are illustrative figures, not measurements of this model. Completeness and comparability require examination; the incomplete individual case in WAI-17 cannot establish the aggregate. The Business Owner's specific dialogue is editorial composition, and local rollout authority must be defined by each organization.

All three show AI-supported comparison or reconstruction followed by human examination and decisions. Dialogue, visual states and exact sequencing are fictional. The shared controller now reads participating roles from story data. Each relevant role page links to the common URL with its own benefit; PO retains its original four stories. Previous/Next remains above Same scene · Two viewpoints. No unfamiliar-tool Business Owner extension to WAI-07 was commissioned by this selection.

## 13 December 2026 · complete role entry and align the PO format

The [author selected](../../01_working/raw-notes/RN-20261213-234156-complete-role-interactions-and-unify-po-format.md) the following additions and the PO format alignment:

| Interaction | Page | Role-specific purpose |
|---|---|---|
| WAI-05 | [Connect evidence](../connecting-evidence/index.html) | PO examines what records omit; Change Agent connects missing voices and prepares a useful conversation. |
| WAI-07 | [Try the idea together](../po-agreement/index.html) | PO develops concrete agreement; Field staff expresses exceptions and checks whether the work can proceed. |
| WAI-09 | [Platform self-service](platform-self-service.html) | Platform makes routine guidance self-service and improves common capabilities; Development finds a path and escalates a concrete gap. |
| WAI-03 / WAI-04 | [Discovery](../discovery/index.html) | PO expands exploration and screens candidates before allocating scarce human tests. |
| WAI-06 | [Challenge the reasoning](../stress-testing/index.html) | PO examines goal–means reasoning alongside inconsistent commitments and operational concerns. |

The four original PO URLs remain the current entry points, generated from stories.json with an explicit output path. Previous visual implementations are retained as `previous-format.html` in their original directories, linked from their descriptors as historical prototypes. They are not loaded by the current pages. The old PO card fragment is historical source material; current cards are generated from the common registry. No duplicate current PO stories are introduced.

The common format has a scene, Previous/Next and frame selection, role viewpoints and intended benefits, organizational question, transcript and sources. Discovery and Stress Testing do not acquire an arbitrary second role merely for layout symmetry. Discovery retains bulb counts, two fixed human slots, seven main frames and an optional three-frame branch with independent controls. Its row counts are nested stages, not additive pools. All figures are fictional. PO agreement retains nine frames; the other migrated stories retain seven. Automatic playback is replaced by the shared reader-paced controls.

WAI-05 adds an editorial role split: the PO frames the evidence question while the Change Agent helps convene the needed people. The unrecorded phone practice is explained by a person, not inferred as fact by AI. WAI-07 preserves human confirmation before notification and durable agreement beyond a disposable prototype. WAI-06 incorporates the previously reviewed goal–means reasoning refinement; AI does not certify that the proposed means will achieve the outcome.

WAI-09 draws on [template rationale](../../01_working/raw-notes/RN-20261213-134404-template-rationale.md), [standards scope](../../01_working/raw-notes/RN-20261213-134404-scope-of-standards.md) and [product/platform boundaries](../../01_working/raw-notes/RN-20261213-155429-pe-business-and-platform-boundary.md). The unresolved correction condition is a fictional composition, not a defect observed in a real service. Product availability judgment stays local; common delivery and traceability remain platform capabilities. Platform staff decide whether a gap warrants shared improvement and verify any change. Guidance maintenance, suitable access and an available human route are prerequisites.

All ten roles now have a Working with AI entry. This coverage is not a commitment to render all twenty inventory candidates or proof of reader benefit. Browser appearance has not been inspected for this revision; controller, route, source and repository checks are separate from audience validation.

## 13 December 2026 · Threat Modeling as an evolving map

The [selected six-frame story](../../01_working/raw-notes/RN-20261213-234739-select-threat-modeling-picture-story.md), [See more risks. Shape a stronger design.](broaden-the-threat-model.html), renders WAI-11 with Security and System Architect viewpoints. It responds to the [broader risk visualization request](../../01_working/raw-notes/RN-20261213-234653-threat-modeling-broader-risk-visualization.md). The accepted page-structure and personal-exploration Artifacts continue to govern its framing.

The visual holds allocation → notification → handover in the center. Two human initial concerns grow into eight illustrative questions spanning access, recipients, shift changes, work context, time, delivery, evidence and consistency. A possible old-notice → wrong-handover → emergency-unavailability chain makes business consequences visible. People then add field context, group overlapping concerns and leave unsupported scenarios open. Proposed safeguards appear on the same flow, followed by a residual emergency-delay question for human judgment.

The [human first model](../../01_working/raw-notes/RN-20261213-161526-security-human-first-threat-model.md), [AI challenge and human revision](../../01_working/raw-notes/RN-20261213-161527-security-ai-challenge-and-human-revision.md), and [understood risk acceptance](../../01_working/raw-notes/RN-20261213-161527-security-understood-risk-acceptance.md) supply the operating sequence. The eight-card set and exact grouping are editorial composition, not a standard taxonomy or observed vulnerabilities. The older source focuses AI output on two questions; this prototype deliberately shows breadth before human triage in response to the newer presentation request. It does not impose an operational finding count.

Security's intended benefit is broader consideration tied to business consequences. System Architect's intended benefit is converting those scenarios into concrete design and verification work. The threat model combines security concerns with operational failure scenarios affecting the protected business outcome; it does not imply every failure is an attack. More candidates do not prove coverage or architecture quality. Proposed safeguards need verification; the scene does not accept risk or claim effectiveness.

`threat_map_markup.py` supplies static, accessible markup; `threat-map.css` supplies responsive styling; the shared controller updates candidate states, consequence chain, safeguards and residual risk. This view replaces the usual three object boxes only for WAI-11. The text transcript includes the changing map content. Checks cover all six map states and both entry routes alongside existing stories. Browser appearance and audience comprehension remain unverified.

## 13 December 2026 · technical threat emphasis replaces the initial WAI-11 framing

The [author correction](../../01_working/raw-notes/RN-20261213-235152-threat-model-technical-risk-emphasis.md) found the initial story too dominated by business-process failure. The current WAI-11 diagram therefore shows client → allocation API → service trust boundaries. Initial authentication-strength and object-authorization questions expand to MITM/peer validation, stolen sessions, replay, service identity, injection and availability. These are illustrative review candidates, not detected vulnerabilities or a complete taxonomy. Earlier handover-focused composition above records the superseded presentation.

One possible stolen-session → unauthorized-allocation → emergency-unavailability chain retains business meaning without dominating the technical inventory. Authentication, session handling and authorization are distinct concerns. Human review examines actual architecture and configuration evidence; proposed safeguards include stronger authentication/session protection, TLS peer validation, per-object authorization and request freshness/replay prevention. These labels are not a complete implementation prescription or verified defenses. Service identity, injection and availability remain explicitly open for further investigation. Recovery routes and remaining exposure still need examination before a human risk decision. Technical examples are editorial fictional additions prompted by the author, not claims that the older source notes specified these controls.

## 13 December 2026 · capability composition and incident timeline

The [author selected](../../01_working/raw-notes/RN-20261213-235445-capability-composition-and-incident-timeline.md) a new [WAI-08 capability story](compose-existing-capabilities.html) and a timeline presentation for [WAI-17](reconstruct-one-incident.html). Both retain the shared controls before the role viewpoints.

WAI-08 has seven frames and PO, EA and System Architect viewpoints. An empty solution becomes a set of candidate identity, notification, equipment-data and workflow capabilities. Owner and use-condition checks expose missing phone-hold coverage and a mismatched workflow assumption. The useful services form a proposed composition while the template is set aside; a local confirmation/handover flow remains to build or adapt. The ending requires owner commitments and integration/fallback checks rather than claiming effortless reuse. The [architecture note](../../01_working/raw-notes/RN-20261213-114954-architecture.md) supports finding capabilities, owners and lifecycle conditions; [alternative mechanisms](../../01_working/raw-notes/RN-20261213-142434-po-alternative-improvement-mechanisms.md) and [product/platform boundaries](../../01_working/raw-notes/RN-20261213-155429-pe-business-and-platform-boundary.md) inform the composition. Catalog entries, owner labels and the incompatible template are fictional editorial examples, not inspected assets.

WAI-17 retains its seven frames and role benefits. Initially scattered records align into a chronological sequence: allocation 22:14, correction accepted 22:15:00, delivered 22:15:04, receipt recorded 22:27 and equipment handed over 22:32. Unknown request time is explicitly outside the dated sequence; actual reading time also remains unknown. The diagram states that spacing is not proportional to elapsed time. Four seconds of platform processing and eighteen minutes from decision to handover remain different measures; neither establishes cause or the full request-to-handover duration. Final checks route to Ops/field, Development and PO/field.

The shared generator uses `composition_markup.py` and `composition.css` for these two visuals. Story data controls component visibility, fit states, composition and missing local work, or timeline ordering, gaps, durations and follow-up. The transcript preserves the information without JavaScript. PO, EA and System Architect link to the new common page; Ops and Development retain the existing incident URL. Checks exercise all 85 main frames, the three optional Discovery frames, new visual states and links. Browser rendering and reader comprehension remain unverified; nothing was published externally.

## 13 December 2026 · change-impact dependency graph

The [author selection](../../01_working/raw-notes/RN-20261213-235759-change-impact-dependency-story.md) adds [One change. Where does it reach?](trace-change-impact.html), a seven-frame System Architect / Development story. It renders the change-impact portion of WAI-15; it is not a complete release or recovery procedure. [Architecture knowledge](../../01_working/raw-notes/RN-20261213-114954-architecture.md) informs dependency and owner examination, while [release decisions and outcomes](../../01_working/raw-notes/RN-20261213-140220-release-decisions-and-outcomes.md) grounds the distinction between assessment and release authority.

A fictional event-field rename spreads through recorded notification and reporting dependencies to downstream consumers. The graph then narrows a path after an illustrative reporting-adapter compatibility check. The legacy consumer retains unknown ownership; the identity service has no dependency shown rather than a claim of zero impact. Suggested contacts become concrete questions for Messaging, Frontend and a Platform contact who can help identify the legacy owner. Verification includes old/new event handling, the staff application's displayed ID and retained adapter regression checks. Unresolved legacy impact remains a decision input, not automatic release permission.

All node names, edges, owner assignments and compatibility results are fictional editorial composition. Graph reachability is a review candidate, not proof of impact; incomplete dependency knowledge remains possible. Arrows represent potential downstream impact, not network traffic. Status text supplements color, a text summary and transcript preserve the changing states, and the diagram has keyboard-accessible horizontal scrolling on narrow screens. `dependency_markup.py` and `dependency.css` keep the layout persistent while the shared controller changes node/edge states and consultation cards. Navigation and visual-state tests include all seven frames; browser appearance and reader comprehension remain unverified.

## 14 December 2026 · catalog-grounded Threat Modeling sequence

At the [author's request](../../01_working/raw-notes/RN-20261214-001641-threat-story-catalog-matching.md), WAI-11 now has eight frames. Two inserted steps show the Threat Modeling Assistant consulting the Attack Case Catalog and using review Skills to match case conditions against target-system context. A three-column panel preserves reference case, conditions/design evidence and the resulting question through subsequent frames.

The fictional example identifies retryable authenticated requests without documented freshness checks as a relevant replay-review candidate. MITM applicability remains unresolved without peer-validation evidence; missing documentation is not evidence that a control is absent. Other technical candidates are retained for examination. Reference case text and target-design details are illustrative, not entries retrieved from a real catalog, detected weaknesses or source-backed incident claims. Human review still checks applicability and chooses safeguards. The transcript includes the panel content; automated checks exercise panel visibility/text, Assistant icons and all eight frames. Shared-story coverage is now 94 main frames; the optional Discovery branch remains unchanged.

## 14 December 2026 · make the starting constraint visible

Following the [author's selection](../../01_working/raw-notes/RN-20261214-161346-constraints-change-and-human-focus.md), first-frame title/dialogue/context were refined for WAI-01, 02, 05, 06, 07, 08, 11, 12 and 18. They now show such constraints as waiting for routine guidance, disconnected plan sections, separate change records or the difficulty of imagining proposed behavior. The other four openings already make their situation concrete and were retained. All examples remain fictional; no current organizational baseline was observed. Frame counts, visual state sequences, role viewpoints and control behavior are unchanged. Overview explains the shared shift; the role-change registry explains role-specific implications.

## 14 December 2026 · visual comparison revision

The [comparison request](../../01_working/raw-notes/RN-20261214-173835-visual-work-shifts.md) introduces a three-part visual for each interaction. The highlighted stage follows the story from the constraint through AI support to the work people still own. These stages express a possible change in attention without measuring saved time. The frame explanation and parallel benefits can be expanded below the controls and stay open while stepping. Discovery distinguishes the expanded candidate pool and fills the two fixed slots at the end. This working revision is separate from the baseline PR.
