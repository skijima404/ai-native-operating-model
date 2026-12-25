# Promotion assessment after the human-agency and DX discussion

16 December 2026. Assessment only; no new Analysis, lifecycle change or Artifact adoption.

## Scope and baseline

Compared the latest local content at d68631f with remote main at c2c8948 after fetching main. Their trees are identical; main adds the merge of PR #6. The working branch was not switched. Since the earlier operating-model milestone d34dd88, 73 Raw Notes and five Observations were added. Reviewed the new model-related sources, existing human-agency Observation, presentation decisions and adopted explanation specification. Presentation changes are not operational evidence.

## Recommended smallest useful set

### C16-01 — Review procedures, reference knowledge and target context are distinct

**Recommendation:** draft Observation of an explicit design clarification. **Basis:** recorded_statement.

Sources: [Skills band and separate failure models](../../01_working/raw-notes/RN-20261214-000928-skills-band-and-separate-failure-models.md), [separate Attack Case Catalog](../../01_working/raw-notes/RN-20261214-001400-attack-case-catalog-separate-from-skills.md), and [Assistant composition](../../01_working/raw-notes/RN-20261214-001508-threat-modeling-assistant-composition.md), each in its author clarification.

Bounded extraction: Threat Modeling Assistant combines review Skills with a separately maintained Attack Case Catalog, applied to target-system context. Procedures describe how to examine; reference knowledge supplies cases and applicability; current context determines relevance. Keep runtime enforcement and human risk decisions distinct. EA Failure Model, Security screening knowledge and specialist threat-model cases retain their different uses.

Increment: the existing [knowledge-purpose Observation](../../02_analysis/observations/OBS-20261213-175318-distinct-knowledge-purposes.md) separates desired architecture, practical guidance and review knowledge. This adds an explicit composition within the review capability. The [presentation specification](../../03_artifacts/explanation-and-page-structure.md), ENABLE-07, already adopts the explanatory composition, but there is no dedicated model-level extraction. Create it for discoverability and precision, not to complete a pipeline or retroactively justify the presentation.

Limits: source statements concern intended composition, not installed Skills, a populated catalog, deployed Assistant or measured threat-model accuracy. Do not generalize this into a mandatory architecture for every AI agent.

### C16-02 — Constraint-following improvement predates AI in the author's DX practice

**Recommendation:** draft Observation of reported practitioner experience. **Basis:** practitioner_experience + recorded_statement.

Sources: [DX moving bottlenecks](../../01_working/raw-notes/RN-20261215-192328-dx-moving-bottlenecks.md), original quote and recollection; [DX experience and AX](../../01_working/raw-notes/RN-20261215-192233-dx-experience-and-ax.md), training reflection and its limits.

Bounded extraction: the author reports already using a cycle of trying a change, observing where constraints move and directing the next improvement there during DX. AI transformation is expected to require comparable transformation skills and people. The latter remains an expectation, not a demonstrated equivalence.

Increment: establishes the reported practice behind the existing [downstream-capacity hypothesis](../../02_analysis/hypothesis-episodes/HYP-20261213-175318-downstream-capacity-and-business-value.md). It clarifies that iterative constraint management is not claimed as an AI-specific invention. Link the experience as context without changing the hypothesis's not_tested result.

Limits: no named case, before/after measure or independent comparison is supplied. Neither the training experience nor the PC analogy validates this operating model. Do not create a Pattern or assert that organizations struggling with DX necessarily fail at AX.

## Optional later hypothesis, not part of the immediate set

### C16-03 — Acceptance of change may coexist with inability to transition together

Sources: [convenience and adoption](../../01_working/raw-notes/RN-20261215-192232-convenience-and-adoption.md) and [shared transition](../../01_working/raw-notes/RN-20261215-192233-shared-transition.md).

A bounded Hypothesis could ask whether a change supported by participants remains blocked by a missing transition method or coordination with dependent parties, rather than disagreement about the goal. This could support the Change Agent/handover discussion without prescribing an organization-wide transformation process.

If prioritized, examine one agreed change with stalled adoption: distinguish perceived benefit, feasible methods, dependency coordination and authority. Evidence of method/coordination barriers despite expressed support would be relevant; disagreement, incentives or unavailable resources could offer alternative explanations. No case is selected and no trial has occurred. Keep Raw unless this question becomes useful for the model or a concrete scene.

## Already represented; avoid duplicate promotion

The proposed [human-agency Observation](../../02_analysis/observations/OBS-20261215-190023-human-agency.md) already derives from nine recent sources. It includes purpose before speed, continuing explainability, ability to redesign work, the timer recollection, reversible architectural choices, reciprocal handover expectations and qualitative development feedback. Do not create seven separate nodes merely because these themes are individually useful.

Its three principles are still candidates; proposed status is not adoption into the accepted [delegation Artifact](../../03_artifacts/operating-model/principles.md). The record explicitly mixes source extraction with editorial synthesis and a fictional illustration. If later turning these into causal claims or an effectiveness test, use a separate Hypothesis rather than treating the illustration as observed evidence. No automatic status or content rewrite is needed for this assessment.

The external article note supplies related discussion as recorded by its earlier inspection. This review did not re-inspect the external article or use it as independent verification of model effectiveness.

## Keep as Raw or reuse existing decisions

- PC-scale transformation, convenience, disappearing tools and handwriting are useful personal analogies and source recollections. They do not establish comparable transition outcomes or a reusable Pattern.
- The timer example is already included in human agency and remains a recollection, not an independently observed successful experiment.
- Qualitative development feedback and handover agreement already have concrete coverage in human agency. Templates, approval thresholds and participation arrangements stay local.
- Presentation navigation, role labels, visual sequences, hosting and feedback invitation have existing specifications, selection records and representation assets. Do not turn each implementation choice into another operating-model Analysis. Author visual feedback is not independent reader validation.
- KGI interpretation, EA learning through reviews and critical-signal visibility from the earlier discussion remain linked in the proposed storyline. Their local-design boundary is deliberate, not a missing process to fill.
- AI coding evolution stays Raw; the SDD comparison stays deferred. The latest development recollections do not reopen either decision automatically.

## Disposition

Recommend C16-01 and C16-02 as the next two draft Observations. Keep C16-03 optional. No new Pattern or automatically adopted principle is warranted. Existing records and source bodies remain unchanged; this report records candidate review only.

## Requested draft creation

The author requested creation after reviewing this assessment. C16-01 and C16-02 now have draft Observations; C16-03 remains optional and Raw. No existing lifecycle status or Artifact selection changes.

- [Review procedures, reference knowledge and target context serve distinct roles](../../02_analysis/observations/OBS-20261216-134124-review-procedure-knowledge-and-context.md)
- [Following moving constraints is part of the reported DX practice](../../02_analysis/observations/OBS-20261216-134124-dx-practice-of-following-moving-constraints.md)

## Review outcome

The author reviewed C16-01 and C16-02 without concerns and requested status progression. Both Observations are now proposed. Their evidence boundaries remain unchanged; C16-03 remains optional and no Artifact is adopted.
