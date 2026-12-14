---
id: REP-other-role-picture-stories
type: representation
status: prototype
tags:
- roles
- representation
- reader-experience
relations:
- type: renders
  target: ART-explanation-and-page-structure
- type: references
  target: RN-20261214-002527-po-role-flow-picture-story
- type: renders
  target: ART-personal-exploration
- type: references
  target: RN-20261213-213326-other-role-picture-stories
- type: references
  target: HYP-20261213-150646-ea-alongside-po
- type: references
  target: HYP-20261213-155429-pe-intent-to-platform-flow
- type: references
  target: HYP-20261213-163624-development-delivery-flow
- type: references
  target: HYP-20261213-163624-ops-day2-learning-flow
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
entry: enterprise-architect.html
---
# Picture stories for the other roles

Nine fictional six-frame stories extend the green personal-exploration presentation. They share controls and visual vocabulary: a human figure, blue AI figure, three changing objects, a highlighted question or concern, and the material passed to the next person. These are narrative prototypes, not implemented AI capabilities, executed trials or adopted organizational procedures. The original four PO stories remain available.

| Role | Story | Catalog case |
|---|---|---|
| Business Owner | [Choose the outcome, not the feature](business-owner.html) | [UC-005](../catalog/uc-005.html) |
| Value Architect | [Bring the missing voice into the room](value-architect.html) | [UC-002](../catalog/uc-002.html) |
| Field staff | [Show the exception a prototype missed](field-users.html) | [UC-004](../catalog/uc-004.html) |
| Enterprise Architect | [Check the assumption behind reuse](enterprise-architect.html) | [UC-010](../catalog/uc-010.html) |
| System Architect | [Design the evidence before the incident](solution-architect.html) | [UC-015](../catalog/uc-015.html) |
| Security | [Understand the risk before accepting it](security.html) | [UC-011](../catalog/uc-011.html) |
| Platform Team | [Turn intent into a usable path](platform.html) | [UC-012](../catalog/uc-012.html) |
| Developer / QA | [Green tests are not the whole agreement](development-qa.html) | [UC-014](../catalog/uc-014.html) |
| SRE / Operations | [Follow evidence before naming a cause](operations-sre.html) | [UC-016](../catalog/uc-016.html) |

## Sources and narrative boundaries

Each story embeds its direct sources in an expandable section; [stories.json](stories.json) preserves frame text and source identities. EA, Platform, Security, Development and Operations use the canonical checkout's more detailed flows as well as earlier notes. Dialogue, the order of these six frames, local decisions and case-specific gaps are fictional editorial composition. Inclusion as a prototype does not promote the source Analyses or select a universal process.

Business Owner focuses on outcome and the possibility of an operational-only change. The Value Architect view illustrates facilitation, not the separate sponsorship responsibility of a Champion. Field staff demonstrate handover exceptions. AI-EA handles routine guidance while human EA supports the risk and reusable intent. System architecture starts from evidence needed for later investigation. Security preserves human-first reasoning and authorized risk acceptance. Platform distinguishes reusable mechanics from business decisions and accounts for existing consumers. Development distinguishes checks, agreement, deployment and activation. Operations separates symptom, cause, recovery and learning; recovery need not await proof of cause.

All nine role pages feature their story directly. Shared case pages also link the corresponding story; UC-002 and UC-004 retain their original PO story and offer an additional role perspective. There are now 13 stories across 11 catalog cases, with 13 remaining working concepts and two unexecuted validation proposals. A story status describes presentation availability, not evidence strength. The underlying catalog's wider extraction scope is unchanged.

## Maintenance and verification

Edit `stories.json`, run `python3 scripts/build_role_stories.py`, then `python3 scripts/build_catalog_pages.py`. Shared `story.css` retains green for people/work, blue for AI and red for concerns; `story.js` implements reader-controlled navigation. JSON is embedded during generation, so local opening requires no fetch, network or server. JavaScript-disabled readers receive a link to the case description. Story content and visual states are text data; no HTML from a frame is executed.

Node checks exercised all 54 frames, previous/next boundaries, direct frame selection, restart, arrow keys, input exclusion and valid/invalid deep links. Static checks verify all role/story/case/source links, case status counts and repeatable generation. Repository checks validate metadata and navigation. Browser visual inspection was not performed under the previously encountered local-file URL restriction; these checks do not establish reader comprehension or layout quality on every device. Nothing was externally published.

## Current coverage · 14 December 2026 · PO role flow

All ten roles now have a six-frame role-flow story. [PO: Choose the change. Follow it through.](po.html) closes the previously pending ROLE-02 content requirement. It follows outcome and boundary agreement, field inquiry, option choice, concrete behavior agreement, delivery/evidence handoff and return to outcomes. The source notes are embedded in the story registry and page. The scenario is fictional; no trial or outcome is reported. PO proposes changes and rollout constraints while the authorized owner retains the decision.

This story explains the PO's participation and handoffs; detailed AI exchanges remain in Working with AI. The PO page links it under Your role in the flow. Controller checks cover all ten stories and 60 frames. Browser appearance and reader comprehension remain unverified. Earlier nine-role descriptions are historical.
