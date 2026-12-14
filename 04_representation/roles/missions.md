---
id: REP-role-missions
type: representation
status: prototype
tags:
- roles
- intent
- representation
relations:
- type: renders
  target: ART-personal-exploration
- type: references
  target: HYP-20261213-150646-ea-alongside-po
- type: references
  target: HYP-20261213-155429-pe-intent-to-platform-flow
- type: references
  target: HYP-20261213-163624-development-delivery-flow
- type: references
  target: HYP-20261213-163624-ops-day2-learning-flow
- type: references
  target: OBS-20261213-145610-po-connected-flow
- type: references
  target: RN-20261213-114954-day-two
- type: references
  target: RN-20261213-140220-disposable-implementation
- type: references
  target: RN-20261213-140220-investigability-by-design
- type: references
  target: RN-20261213-140220-risk-led-review-scope
- type: references
  target: RN-20261213-140220-role-handoffs
- type: references
  target: RN-20261213-142434-po-alternative-improvement-mechanisms
- type: references
  target: RN-20261213-142434-po-missing-participants-and-evidence
- type: references
  target: RN-20261213-142434-po-po-development-handoff
- type: references
  target: RN-20261213-142434-po-value-hypothesis-guardrails
- type: references
  target: RN-20261213-142434-po-value-stream-boundary
- type: references
  target: RN-20261213-150646-ea-assumptions-and-evidence
- type: references
  target: RN-20261213-160232-golden-path-as-ai-guardrail
- type: references
  target: RN-20261213-161526-security-human-first-threat-model
- type: references
  target: RN-20261213-161527-security-ai-challenge-and-human-revision
- type: references
  target: RN-20261213-161527-security-understood-risk-acceptance
- type: references
  target: RN-20261213-163623-development-design-investigation-evidence
- type: references
  target: RN-20261213-163624-development-green-tests-and-escalation
- type: references
  target: RN-20261213-163624-operations-claim-gate
- type: references
  target: RN-20261213-163624-operations-recovery-and-causal-validation
- type: references
  target: RN-20261213-164713-machine-readable-agreement-and-readiness
- type: references
  target: RN-20261213-214653-role-missions
entry: po.html
---
# Three missions behind each role

The author requested approximately three missions per role, clarifying that PO feature definition serves deciding what can produce meaningful business change. The [request](../../01_working/raw-notes/RN-20261213-214653-role-missions.md) grounds that framing. [missions.json](missions.json) preserves stable mission IDs, concise descriptions and direct sources for each role. These are editorial condensations of the exploration's role proposals, not empirical claims about current jobs, formal role standards or a new allocation of authority.

All ten [role pages](catalog-navigation.md) place the missions before their stories and use-case lists. A compact three-column layout becomes one column on narrow screens. The PO page retains its existing AI/collaboration summary and four story cards. Top-page navigation is unchanged.

The mission framing explains the outcome served by the familiar activity rather than claiming all organizations misunderstand the role. PO can choose operational change as well as software. Champion and Value Architect responsibilities remain distinguished within their combined view; Security provides analysis while the authorized Risk Owner judges residual exposure. People may hold several roles. Staffing, training and local processes remain organizational choices.

## Mission inventory and sources

### PO

Feature definition serves a larger mission: decide what to create or change to produce a meaningful business outcome.

- **Choose the change worth making:** Decide whose work should improve and which outcome is worth pursuing.
- **Choose what to build or try:** Use alternatives and concrete examples to agree on a promising change. An operating change may be enough.
- **Follow through to the outcome:** Check what changed in use, including side effects, and decide what to learn or change next.

Sources: [RN-20261213-214653-role-missions](../../01_working/raw-notes/RN-20261213-214653-role-missions.md) · [OBS-20261213-145610-po-connected-flow](../../02_analysis/observations/OBS-20261213-145610-po-connected-flow.md)

### BO

Funding and approval express a choice about which business change deserves commitment.

- **Set the outcome and boundaries:** Make the intended business change and what must be protected clear.
- **Commit to a worthwhile next step:** Choose the scope and tradeoffs the organization is prepared to pursue.
- **Reconsider the commitment:** Use outcome evidence to continue, redirect or stop, rather than treating the initial approval as permanent.

Sources: [RN-20261213-142434-po-value-stream-boundary](../../01_working/raw-notes/RN-20261213-142434-po-value-stream-boundary.md) · [RN-20261213-142434-po-alternative-improvement-mechanisms](../../01_working/raw-notes/RN-20261213-142434-po-alternative-improvement-mechanisms.md) · [RN-20261213-142434-po-value-hypothesis-guardrails](../../01_working/raw-notes/RN-20261213-142434-po-value-hypothesis-guardrails.md)

### VA

Sponsorship and facilitation help people reach a grounded decision together.

- **Keep the purpose present:** The Champion sustains support for the intended value as interests and constraints emerge.
- **Bring the needed voices together:** The Value Architect connects decision makers with the people who know the work and its constraints.
- **Make the next decision possible:** Keep evidence, alternatives, dissent and unknowns visible for the authorized decision maker.

Sources: [RN-20261213-140220-role-handoffs](../../01_working/raw-notes/RN-20261213-140220-role-handoffs.md) · [RN-20261213-142434-po-missing-participants-and-evidence](../../01_working/raw-notes/RN-20261213-142434-po-missing-participants-and-evidence.md)

### FIELD

Trying a screen is one way to discover whether the proposed work will actually serve people.

- **Make real work visible:** Bring tacit practices, exceptions and handovers into the shared picture.
- **Test the change in context:** Try the proposed behavior, including the awkward moments that a normal-path demo can miss.
- **Show what changed in use:** Return the effects on waiting, workload and practical usability to the next decision.

Sources: [RN-20261213-142434-po-po-development-handoff](../../01_working/raw-notes/RN-20261213-142434-po-po-development-handoff.md) · [RN-20261213-140220-disposable-implementation](../../01_working/raw-notes/RN-20261213-140220-disposable-implementation.md)

### EA

Architectural reviews serve a direction: help the organization make coherent changes toward its intended future.

- **Keep architectural intent useful:** Evolve the desired direction and the distinct guidance needed to make decisions under current constraints.
- **Guide consequential design choices:** Use AI-EA for routine guidance and focus human expertise on high-risk assumptions and intent changes.
- **Turn learning into reusable direction:** Bring recurring findings into guidance and work with Platform to make justified defaults usable.

Sources: [HYP-20261213-150646-ea-alongside-po](../../02_analysis/hypothesis-episodes/HYP-20261213-150646-ea-alongside-po.md) · [RN-20261213-150646-ea-assumptions-and-evidence](../../01_working/raw-notes/RN-20261213-150646-ea-assumptions-and-evidence.md) · [RN-20261213-140220-risk-led-review-scope](../../01_working/raw-notes/RN-20261213-140220-risk-led-review-scope.md)

### SA

A system design connects a business intention to behavior that can be built, changed and operated.

- **Make the intended change feasible:** Balance structure, quality requirements and real constraints with the people affected by them.
- **Make assumptions testable:** Name the evidence needed to verify the design, distinguish failures and support recovery.
- **Keep implementation and intent aligned:** Revisit structural decisions as the system changes and route changed assumptions to the right people.

Sources: [RN-20261213-140220-investigability-by-design](../../01_working/raw-notes/RN-20261213-140220-investigability-by-design.md) · [RN-20261213-114954-day-two](../../01_working/raw-notes/RN-20261213-114954-day-two.md) · [RN-20261213-163623-development-design-investigation-evidence](../../01_working/raw-notes/RN-20261213-163623-development-design-investigation-evidence.md)

### SEC

Security analysis helps people understand exposure and act within an explicit risk decision.

- **Make risk understandable:** Security and designers examine threats, controls and the consequences that remain.
- **Enable an informed risk decision:** The authorized Risk Owner judges residual exposure; specialists supply analysis and evidence.
- **Keep protection valid as work changes:** Preserve the ability to recognize invalid assumptions and revisit controls and risk decisions.

Sources: [RN-20261213-161527-security-ai-challenge-and-human-revision](../../01_working/raw-notes/RN-20261213-161527-security-ai-challenge-and-human-revision.md) · [RN-20261213-161527-security-understood-risk-acceptance](../../01_working/raw-notes/RN-20261213-161527-security-understood-risk-acceptance.md) · [RN-20261213-161526-security-human-first-threat-model](../../01_working/raw-notes/RN-20261213-161526-security-human-first-threat-model.md)

### PLAT

A platform makes useful ways of working accessible to developers and agents across initiatives.

- **Make the intended path usable:** Combine architectural intent with developer, security and operational needs in discoverable capabilities.
- **Make shared contracts dependable:** Provide reusable defaults, traceable context and enforced constraints while keeping product decisions with the product.
- **Improve the path across consumers:** Learn from friction and evidence gaps, and account for existing versions, adoption and migration.

Sources: [HYP-20261213-155429-pe-intent-to-platform-flow](../../02_analysis/hypothesis-episodes/HYP-20261213-155429-pe-intent-to-platform-flow.md) · [RN-20261213-160232-golden-path-as-ai-guardrail](../../01_working/raw-notes/RN-20261213-160232-golden-path-as-ai-guardrail.md)

### DEV

Implementation turns agreed intent into behavior whose readiness and effects can be examined.

- **Make the intended behavior real:** Build and revise concrete solutions while preserving purpose, exceptions and acceptance intent.
- **Establish what is ready to proceed:** Connect tests and review evidence to the agreed version, scope and next action.
- **Make change operable and learnable:** Deliver with evidence paths and recovery preparation, then bring findings back into implementation and tests.

Sources: [HYP-20261213-163624-development-delivery-flow](../../02_analysis/hypothesis-episodes/HYP-20261213-163624-development-delivery-flow.md) · [RN-20261213-163624-development-green-tests-and-escalation](../../01_working/raw-notes/RN-20261213-163624-development-green-tests-and-escalation.md) · [RN-20261213-164713-machine-readable-agreement-and-readiness](../../01_working/raw-notes/RN-20261213-164713-machine-readable-agreement-and-readiness.md)

### OPS

Operations helps the service support real work and makes experience usable in the next design.

- **Support the outcome in use:** Read business and technical signals together and act within the applicable recovery conditions.
- **Investigate with justified conclusions:** Connect context and incident-time evidence, keeping symptoms, hypotheses and confirmed findings distinct.
- **Reduce the next operational burden:** Return gaps to design and Platform, including changes that eliminate recurring work before automating it.

Sources: [HYP-20261213-163624-ops-day2-learning-flow](../../02_analysis/hypothesis-episodes/HYP-20261213-163624-ops-day2-learning-flow.md) · [RN-20261213-163624-operations-claim-gate](../../01_working/raw-notes/RN-20261213-163624-operations-claim-gate.md) · [RN-20261213-163624-operations-recovery-and-causal-validation](../../01_working/raw-notes/RN-20261213-163624-operations-recovery-and-causal-validation.md)

## Maintenance and verification

Edit `missions.json` and run `python3 scripts/build_catalog_pages.py`. The PO mission block has explicit markers so regeneration replaces it without duplication. Checks verify exactly three missions per role, all source paths, a single mission section per role page and repeatable generation. Repository and whitespace checks passed. Browser visual inspection remains unperformed under the previously encountered local-file restriction; no reader outcome is inferred.

## Change Agent presentation update

Under the [adopted structure](../../03_artifacts/explanation-and-page-structure.md), the reader-facing VA view now uses Change Agent and missions about sharing purpose, connecting needed people and supporting trials and learning. `missions.json` holds the current display prose. The earlier inventory above preserves the prior wording; source roles and identifiers have not been retrospectively renamed.
