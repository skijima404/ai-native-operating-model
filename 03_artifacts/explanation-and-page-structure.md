---
id: ART-explanation-and-page-structure
type: artifact
status: accepted
tags:
- representation
- reader-experience
- roles
- intent
relations:
- type: adopted_from
  target: OBS-20261213-225236-presentation-structure-agreements
- type: references
  target: ART-personal-exploration
- type: references
  target: RN-20261213-225236-presentation-spec-adoption
- type: references
  target: RN-20261214-000332-enabling-assets-map-and-repository-example
- type: references
  target: RN-20261214-000550-adopt-enabling-assets-page-spec
- type: references
  target: RN-20261214-000928-skills-band-and-separate-failure-models
- type: references
  target: RN-20261214-001508-threat-modeling-assistant-composition
- type: references
  target: RN-20261214-002107-final-implementation-spec-reconciliation
- type: references
  target: RN-20261214-161346-constraints-change-and-human-focus
- type: references
  target: RN-20261214-170103-integrate-follow-one-change
scope: Current explanatory intent and information architecture for the browser exploration;
  implementation coverage is tracked separately.
decision: On 2026-12-13 the author explicitly requested consolidating the recorded
  needs and agreements into an Artifact before changing page implementation. On
  2026-12-14 the author explicitly adopted the enabling-assets page requirements
  as an amendment to this specification. Later explicit presentation selections
  and the 2026-12-14 reconciliation request authorize the current story-format
  requirements and implementation snapshot below.
limits: Adopts presentation direction only, not a validated operating model, universal
  job definitions, all story scripts, a deployment, or evidence of reader outcomes.
  Exact document wording has not had a separate line-by-line review.
revisit: Revisit when the author changes audience or explanation goals, role boundaries
  or navigation, or when reader feedback shows the distinction between role flow and
  AI interaction is unclear.
skip_reason: Direct adoption of recorded normative presentation choices needs no causal
  hypothesis, experiment or Pattern.
---
# Explanation and page structure

**Current specification · adopted 13 December 2026 · reconciled with implementation 14 December 2026**

This is the current source for what the exploration should explain and how readers should find it. It complements the accepted [personal-exploration framing](personal-exploration.md). It does not supersede that wording or adopt the proposed operating model as proven practice. The [agreement extraction](../02_analysis/observations/OBS-20261213-225236-presentation-structure-agreements.md) links each choice to its conversation source; the [explicit request](../01_working/raw-notes/RN-20261213-225236-presentation-spec-adoption.md) originally authorized documentation before implementation. Subsequent implementation selections and the [reconciliation request](../01_working/raw-notes/RN-20261214-002107-final-implementation-spec-reconciliation.md) establish the current contract below. The original restriction is historical, not a present block on already authorized implementation.

## Explanatory intent

| ID | Selected direction |
|---|---|
| EXPL-01 | Help a practitioner enter through a familiar role and understand the intended business change, the role's mission, its relationships with people, and concrete ways of working with AI. |
| EXPL-02 | Keep “Stay focused on outcomes.” as a guiding idea. Ask whose work improves; more ideas, code or releases alone are not the outcome. Not building, changing operations or stopping remain possible decisions. |
| EXPL-03 | Distinguish three reader questions: what this role exists to achieve; how it participates in shared work; and how a person interacts with AI in a specific situation. |
| EXPL-04 | Describe human judgment and handoffs, not only tool capability. Keep consequential prerequisites and constraints visible while leaving concrete organizational processes to local design. |
| EXPL-05 | Preserve the personal-exploration tone, fictional-example labels and separation between intended benefits and measured effects. Retain green as the current visual direction and prefer concise, reader-paced visual explanation. |
| EXPL-06 | Explain the change in what people can routinely examine, rather than relying only on familiar good-practice statements. Overview introduces the intended shift from preparation-effort and specialist-time constraints toward broader, more frequent access to support. Role introductions explain the local change; story openings ground a relevant constraint in a concrete scene. These are proposed changes and fictional starting conditions, not universal diagnoses or measured productivity claims. |

EXPL-01 and EXPL-04 continue the [project intent](../docs/project/intent.md); the source table in the extraction grounds the later refinements. No requirement here asserts that the current audience has understood the model.

## Top page

The top-level explanation has three elements, in this order:

| ID | Element | Reader question and behavior |
|---|---|---|
| TOP-01 | **Overall Idea** | What does this material mean by an AI Native SDLC Operating Model? Provide entry to the overall explanation, including outcome focus, an illustrative familiar workflow, a possible connected workflow, and what the exploration does not mean. The separately linked Overview links to Follow one change under FLOW-01–03 and provides entry to “What makes this possible” under ENABLE-01–07. |
| TOP-02 | **Who is involved and when** | Which roles participate across the work? Keep the role/phase map as the role entry. Only role names are clickable within the table. Remove phase-cell/count clicks that expose detailed use cases. |
| TOP-03 | **About this exploration** | Explain that this is an evolving personal exploration, not a universal prescription or evidence of achieved benefits. Keep fictional scenarios and local organizational choices clear. |

The map is not a staffing plan or a compulsory stage-gate sequence. Preserve the possibility of parallel participation and feedback. A missing catalog mapping must not imply that a real-world role is absent. The restriction on click targets in TOP-02 does not disable Overall Idea, return navigation or source links outside the table.

The implemented role map uses noninteractive filled/outlined marks for role-focus/collaboration mappings and omits a duplicate role-shortcut list. Its eight groupings are Frame & discover, Plan & agree, Design, Build & verify, Deliver, Operate, Learn and Across phases. These marks describe catalog mappings, not intensity or staffing. Do not add a fourth top-level explanation area for a full catalog.

## Follow one change

The [integration selection](../01_working/raw-notes/RN-20261214-170103-integrate-follow-one-change.md) brings the [lifecycle story](../04_representation/one-change-prototype/index.html) into the Overview journey. The existing prototype URL remains valid.

| ID | Selected direction |
|---|---|
| FLOW-01 | Offer Follow one change from Overview after the workflow comparison and before What makes this possible. Provide return links to Overview and the role map. Keep the three top-level elements. |
| FLOW-02 | Follow one fictional equipment improvement across eleven reader-paced handoffs. Keep the outcome and emergency-access condition visible. Highlight sender, receiver, decision, material passed forward and AI support. Show both the return to field inquiry and the parallel return of operational learning to Platform and Architecture. |
| FLOW-03 | Use the shared green story styling, typography, navigation and controls. Retain numbered selection, Previous/Next, replay, keyboard arrows, full-route toggle and the expandable handoff list. The map groups architectural roles for clarity. The order illustrates one possible route and allows overlapping work. |

This cross-role story complements the ten role-flow stories and thirteen interaction stories. It is counted separately from those registries.

## What makes this possible

**Amendment adopted 14 December 2026.** The [page selection](../01_working/raw-notes/RN-20261214-000332-enabling-assets-map-and-repository-example.md) and [explicit specification-update request](../01_working/raw-notes/RN-20261214-000550-adopt-enabling-assets-page-spec.md) authorize these requirements. This bounded normative amendment is recorded directly from the requests; no new causal Analysis or effectiveness claim is needed.

| ID | Selected direction |
|---|---|
| ENABLE-01 | Provide **What makes this possible** as a separate page linked from Overview. Keep the three top-level elements TOP-01–03; this page is part of the Overall Idea journey, not a fourth top-level explanation area. Include return navigation to Overview. |
| ENABLE-02 | Show the information and shared capabilities behind the interaction stories across phases. Distinguish where they are **used** from where they are **created or updated**. Explain that activities overlap and learning returns to earlier work; avoid assigning each asset exclusively to one production phase. |
| ENABLE-03 | Include work context and ideas; Architecture Knowledge Graph; EA Failure Model; Security Failure Model; intent, examples and acceptance; platform paths and controls; operational context and evidence. Preserve their different purposes. Each layer explains what it contains, what feeds updates and which participants keep it useful, without prescribing local staffing. EA Failure Model supports architectural failure review; Security Failure Model supports security-risk screening. Distinguish the latter from specialist cases and countermeasure knowledge used in detailed Threat Modeling. |
| ENABLE-04 | Make the supporting work concrete without implying a complete organization-wide platform is required first. Explain linked records as a possible starting form for architectural knowledge, without requiring a graph-database implementation or claiming records alone deliver every demonstrated capability. Retain ownership, source access, suitable permissions, maintenance and enforced-control prerequisites. |
| ENABLE-05 | Use **the author's repository** as the concrete starting example. Provide an inspectable source-to-page chain through Raw Note → Analysis → Artifact → Representation, plus repository and working-method links. Refer to actual assets rather than inventing a rollout recipe. Distinguish linked working knowledge from an implemented enterprise Knowledge Graph or production assistant. Do not imply local working files are already published on GitHub. |
| ENABLE-06 | Label phase mapping as explanatory emphasis, not a required sequence, exclusive responsibility assignment or measured feasibility claim. A blank cell must not mean an asset cannot be used there. Creation/update markers do not imply automatic AI updates. Retain personal-exploration framing and intended-benefit limits. |
| ENABLE-07 | Place **Skills & review workflows** as a horizontal band immediately below the supporting-assets table, spanning the layers rather than becoming part of Intent, Examples & Acceptance or another phase row. Explain reusable procedures that take a question and working material, consult relevant knowledge, examine reasoning and return findings, sources, uncertainty and next checks to people. Include plan stress testing, Threat Modeling and change-impact analysis as illustrative examples. Describe **Threat Modeling Assistant** as a composition of review Skills and a separately maintained **Attack Case Catalog**, used with target-system context. The catalog supplies sourced attack cases/patterns, prerequisites, consequences, countermeasures and applicability; Skills guide examination against architecture, data flows, trust boundaries and existing safeguards. The Assistant challenges a human draft and returns relevant candidates, evidence, uncertainty and questions. Keep this composition distinct from Security Failure Model screening knowledge. People retain change, testing and risk decisions; review results can improve the procedures. Distinguish reference knowledge, review procedure and runtime enforcement. Do not present workflow examples as installed executable Skills or guaranteed validation. |

The initial map groups the work as Discover, Agree & design, Build & verify, Deliver, Operate and Learn. Exact column grouping and symbols may evolve if the use/update distinction and cross-phase relationships remain clear. Concise disclosures may carry layer details so the map remains scannable.

The implemented repository example follows the page-structure Raw Note, its agreement Analysis, this accepted Artifact and the PO page. The specific example may change to another genuine, inspectable chain as the repository evolves. The page should help readers identify the supporting work, not assert that reader confidence, implementation feasibility or operational benefits have been demonstrated.

## Every role page

The main explanatory content has exactly these three sections, in this order. Title, brief introduction, navigation and discreet provenance links are supporting UI, not additional explanatory sections.

| ID | Section | Purpose and content boundary |
|---|---|---|
| ROLE-01 | **Your mission** | Approximately three outcome-oriented missions. Explain what the role makes possible, not only what documents, features or reviews it produces. For PO, defining features serves deciding what to create or change to produce a meaningful business outcome. |
| ROLE-02 | **Your role in the flow** | A representative role-flow picture story: who the role works with, what it judges, what it passes onward and what learning returns. AI may appear, but the main question is how this role participates. |
| ROLE-03 | **Working with AI** | A curated set of concrete interaction stories selected by the goal a reader wants to achieve. Begin with a compact role-specific constraint → possible AI-enabled change → next human responsibility explanation, within this same section. Explain the situation, information or question given to AI, AI's response, the person's judgment, and the intended benefit for this role. This is not the full use-case catalog. |

Use ROLE-03's interaction elements as an editorial completeness check, not a mandatory five-frame layout or verbatim on-screen headings. Preserve the distinction between AI's proposed support and the person's authority. Show a material limitation or remaining dependency where it changes the example; do not invent a local operating manual to fill every open question.

### Benefits belong to the viewpoint

**AI-01:** Similar interactions can appear for more than one role. Explain what changes for the role being addressed, rather than merely repeating a generic AI capability list.

For example, AI-assisted assumption/evidence comparison could help EA direct attention to consequential cross-initiative concerns, while helping a system architect identify what must be tested or revised in a particular design. These are illustrative editorial benefit framings, not selected scripts or measured effects. Shared mechanisms, source facts and constraints should remain consistent across views. Shared pages with role-specific entry cards are now selected under AI-02–06. The current inventory is recorded below; it is not a fixed quota for future stories.

### Shared interaction-page contract

| ID | Current selected behavior |
|---|---|
| AI-02 | Reuse a shared story URL for participating roles, with role-specific entry titles and intended benefits. Support one, two or three viewpoints as the scene needs. Do not invent a second role solely for symmetry. Keep one common sequence and consistent source facts. |
| AI-03 | Place the common scene first, then Previous/Next and frame selection, then the role-viewpoint section. Each frame updates the role's interpretation; a persistent benefit states what that role aims to gain. Retain restart, arrow-key navigation and a final organizational question. Main interaction playback is reader-controlled, with no timed autoplay. |
| AI-04 | Use a common green visual shell while allowing scene-specific visuals. Preserve the original four PO URLs as current entry points. Discovery retains an expanding bulb funnel, two fixed human-test slots and an independently controlled optional rejection/revision branch. PO agreement retains human confirmation before notification and durable agreement beyond the prototype. |
| AI-05 | Let the visual match the explanation: a persistent technical threat map for WAI-11; scattered records becoming a timeline with explicit gaps for WAI-17; candidates assembling into a design with unsuitable pieces set aside for WAI-08; and an impact graph that expands, narrows by evidence and exposes owners for WAI-15. A reachability path or catalog match is a candidate for examination, not a verified outcome. |
| AI-06 | In WAI-11, show Threat Modeling Assistant consulting the Attack Case Catalog and using review Skills to match case prerequisites against target-system context. Show reference case, conditions/design evidence and result/next check. Distinguish relevant candidates from missing evidence, then human verification, proposed safeguards and remaining risk. Catalog examples and target facts are fictional unless sourced otherwise; no live retrieval, deployed Assistant or accuracy claim is implied. |
| AI-07 | Keep text transcripts, source/scope disclosures and return links to participating roles. Current stories use embedded data and local assets, so frame navigation does not require runtime network retrieval. Shared styling is maintained in CSS files; static Overview may retain page-specific inline CSS. Earlier PO versions and the old card fragment remain historical assets, not the current role-entry path. |
| AI-08 | At the start of Working with AI, before story cards, show a concise headline and three connected statements: where effort is constrained, what AI may change and where people focus next. Tailor this to each role; do not replace missions or the role-flow story, add a fourth main section, or repeat a generic capability claim for every role. Frame the baseline as a possible situation, not a diagnosis of every organization. |
| AI-09 | Review interaction-story openings for a visible constraint. Strengthen an opening only where needed; preserve strong existing anchors such as scarce human-test slots, scattered incident records or repeated platform questions. Keep first-frame dialogue concise and fictional. Preserve the human-draft principle in Threat Modeling and the difference between self-service support and a mandatory AI gate. |

These requirements consolidate the selected [shared architecture stories](../01_working/raw-notes/RN-20261213-231940-shared-architecture-ai-stories.md), [PO format alignment](../01_working/raw-notes/RN-20261213-234156-complete-role-interactions-and-unify-po-format.md), [technical threat emphasis](../01_working/raw-notes/RN-20261213-235152-threat-model-technical-risk-emphasis.md), [composition/timeline selection](../01_working/raw-notes/RN-20261213-235445-capability-composition-and-incident-timeline.md), [impact-graph selection](../01_working/raw-notes/RN-20261213-235759-change-impact-dependency-story.md) and [catalog-matching request](../01_working/raw-notes/RN-20261214-001641-threat-story-catalog-matching.md), together with the recorded control-placement request in project status. The reconciliation records existing authorized behavior, not new story production.

### Role naming

**NAME-01:** Use **Change Agent** as the reader-facing label for the role currently grouped as Champion / Value Architect. Do not use AI Champion as the new selected label. This keeps the presentation oriented toward change rather than a particular framework or AI-tool adoption.

The conversation suggests connecting purpose, people, trial and learning as its mission territory. Three current missions are implemented in [the mission registry](../04_representation/roles/missions.json), with their framing documented in [the mission descriptor](../04_representation/roles/missions.md). This label choice does not grant the role another person's decision authority. Existing source notes, references, historical labels and IDs retain their meaning; The implemented compatibility choice retains the VA key and value-architect.html path while displaying Change Agent. The other nine role views remain in scope.

## Site and repository responsibilities

**REPO-01:** Preserve the comprehensive role-based catalog, stable case IDs, direct sources, organizational questions and supporting analyses as material for people exploring the repository. Remove full catalog sections, including “Explore the full PO catalog,” from the role-page explanation. Removing them from the reader journey is not permission to delete their source assets or historical links.

The browser experience provides an understandable, selected view. The repository supports deeper reading and reuse. Current footers expose repository/source routes using relative links. The supporting-assets page also links the configured GitHub origin and warns that local content may be ahead. Publication and hosted source-link packaging remain unimplemented. Do not treat existing catalog case counts or coverage as a mandate to generate a story for every case.

## Adoption and implementation are different states

This Artifact is **accepted as explanation/structure guidance**. At adoption, the pages were prototypes of an earlier composition. They must not be described as implementing this specification merely because this document exists. Future representation updates should reference this Artifact and report which requirements they implement.

| Area | Current state at adoption | Later alignment needed |
|---|---|---|
| Overall Idea | A separate visual Overview exists with outcome focus. | Review its entry against TOP-01; retain the selected framing. |
| Top map | Role names link to role pages; numbered phase cells expand into case links. | Remove cell-to-case interaction for TOP-02. Decide the noninteractive marker treatment. |
| Role missions | Three missions exist for each of ten role views. | Align section naming and review Change Agent wording. |
| Role-flow stories | Nine non-PO representative stories exist. | Present them under ROLE-02. A distinct PO role-flow story is not yet supplied. |
| AI-interaction stories | PO has four illustrated goal-based stories. | Place these under ROLE-03; select dedicated role-specific interaction stories for other roles. Existing role-flow stories do not automatically fill this need. |
| Catalog sections | PO has a full-catalog section; other role pages show detailed case lists. | Keep the catalog in the repository and remove those lists from the role-page main explanation. |
| Role label | Pages and registry still use Champion / Value Architect and related identifiers. | Apply Change Agent in the reader-facing presentation without silently rewriting historical sources. |

The original specification-recording task was documentation-only. A subsequent explicit author instruction authorized implementing this specification; that does not authorize external publication or deletion of repository catalog assets.

## Remaining editorial and delivery work

1. Review the newly implemented PO role-flow story for clarity. ROLE-02 now has a dedicated story for all ten roles; detailed Working with AI scenes remain separate.
2. Refine selected stories after author or reader review; the current inventory does not require rendering every catalog item.
3. Before external publication, resolve hosting and repository/source links. Static local pages are implemented; a deployed Sites experience has not been established.
4. Browser layout, assistive-technology behavior and audience comprehension remain unverified by this reconciliation.

No fixed future story count, universal role definition, new metrics program or validated operating-model effect is adopted. Organizational staffing, training, governance and thresholds remain local choices.

## Alignment checklist for later implementation

- The top explanation has TOP-01–03; only role-name links are interactive in the role/phase table.
- Overview links to the supporting-assets page; ENABLE-01–07 preserve the use/update map, practical prerequisites and actual repository example.
- Each role exposes ROLE-01–03 in order, with distinct reader purposes.
- AI interaction examples meet AI-01; intended benefits are not presented as observed results.
- NAME-01 is visible while historical source identity remains traceable.
- REPO-01 preserves the detailed catalog outside the main role-page explanation.
- Current implementation coverage is reported separately from this Artifact's accepted status.

Repository checks verify structure and links. They do not verify these explanations' effects on readers.

## Implementation update · 13 December 2026

The subsequent [implementation request](../01_working/raw-notes/RN-20261213-225650-implement-page-structure.md) authorized page changes. The [representation coverage record](../04_representation/roles/catalog-navigation.md) now reports structural alignment and remaining content gaps. The table above preserves the state at adoption, not the present page inventory. No new operating-model claims or reader outcomes follow from implementation.

## Partial story coverage update · 13 December 2026

[WAI-01 and WAI-02](../04_representation/working-with-ai/README.md) now provide shared Working with AI pages for EA and System Architect, with parallel role-specific benefits. This advances AI-01 for those two interactions only. Other role interaction coverage and the dedicated PO role-flow story remain incomplete. The state-at-adoption table remains historical.

## Specification and implementation update · 14 December 2026

ENABLE-01–06 are adopted as current presentation requirements. The [supporting-assets representation](../04_representation/enablers/README.md) and [Overview](../04_representation/overview/README.md) already implement the selected navigation, map and repository example. This amendment brings the specification into alignment; it makes no further page changes or publication decision. Historical coverage entries above retain their original scope; current story coverage remains in the representation records and project status.

## Amendment · 14 December 2026 · failure models and review procedures

The [author selection](../01_working/raw-notes/RN-20261214-000928-skills-band-and-separate-failure-models.md) updates ENABLE-03 to seven distinct supporting layers and adds ENABLE-07. EA Failure Model and Security Failure Model replace the combined failure/security entry. Their scope follows the [EA knowledge distinction](../01_working/raw-notes/RN-20261213-152727-ea-knowledge-purposes-and-implementation-experience.md) and [Security knowledge purposes](../01_working/raw-notes/RN-20261213-161526-security-knowledge-purposes.md). Skills occupy a cross-layer band: they describe how knowledge is used, while Intent, Examples & Acceptance supplies working material to examine. The implemented page and specification now reflect this selection. This amendment neither creates executable Skill packages nor claims their effectiveness.

## Clarification · 14 December 2026 · Threat Modeling Assistant composition

The [explicit selection](../01_working/raw-notes/RN-20261214-001508-threat-modeling-assistant-composition.md) clarifies ENABLE-07: Threat Modeling Assistant includes both review Skills and an Attack Case Catalog, not merely an execution-role label in the Skills band. The [catalog clarification](../01_working/raw-notes/RN-20261214-001400-attack-case-catalog-separate-from-skills.md) preserves the catalog as a separate knowledge asset. Target-system context enables applicability checks; people retain design and risk decisions. The page explains this composition inside the cross-layer band without adding another phase row. No catalog package, executable Assistant or validated accuracy result is asserted.

## Current implementation snapshot · 14 December 2026

This snapshot supersedes the coverage statements in the historical dated entries above. It does not replace the normative requirements or make the implementation complete by definition.

- Ten role pages each contain three missions and exactly ROLE-01–03 in order.
- Ten role-flow stories contain 60 frames, including the subsequently selected PO story. ROLE-02 coverage is now complete.
- Thirteen Working with AI pages contain 94 main frames, with 25 role-to-story routes. Discovery has a separate three-frame optional branch. WAI-03/04 share one page; WAI-15 covers change-impact analysis rather than the whole release/readiness inventory topic.
- The supporting-assets map has seven rows and six phase columns, followed by the cross-layer Skills band and the Assistant composition explanation. This phase grouping serves a different question from the top role map's eight columns.
- The 26-case catalog remains available in repository-oriented assets. Its original case/role-flow mappings do not define current Working with AI coverage; the interaction registry does.
- Twenty-three current picture stories total ten role-flow pages plus thirteen interaction pages. Retained earlier prototypes are excluded from that count.

| Interaction | Roles | Main frames | Current page / visual |
|---|---|---|---|
| WAI-01 | EA, System Architect | 7 | [Find the intent. Keep design moving.](../04_representation/working-with-ai/intent-on-demand.html) · shared scene |
| WAI-02 | EA, System Architect | 7 | [Review the design. Bring the hard questions.](../04_representation/working-with-ai/self-service-review.html) · shared scene |
| WAI-12 | System Architect, Security | 7 | [Small changes. A different promise.](../04_representation/working-with-ai/notice-intent-drift.html) · shared scene |
| WAI-17 | Ops / SRE, Development / QA | 7 | [Scattered records. One useful picture.](../04_representation/working-with-ai/reconstruct-one-incident.html) · incident-timeline |
| WAI-18 | PO, Business Owner | 7 | [The average improved. Whose work got harder?](../04_representation/working-with-ai/look-beyond-the-average.html) · shared scene |
| WAI-05 | PO, Change Agent | 7 | [Connect evidence. Bring the right people together.](../04_representation/connecting-evidence/index.html) · shared scene |
| WAI-07 | PO, Field staff | 9 | [Try the idea. Change it together.](../04_representation/po-agreement/index.html) · shared scene |
| WAI-03-04 | PO | 7 | [Explore more. Bring stronger candidates.](../04_representation/discovery/index.html) · shared scene |
| WAI-06 | PO | 7 | [Challenge the reasoning behind the plan.](../04_representation/stress-testing/index.html) · shared scene |
| WAI-09 | Platform, Development / QA | 7 | [Find the path. Improve it for the next team.](../04_representation/working-with-ai/platform-self-service.html) · shared scene |
| WAI-11 | Security, System Architect | 8 | [See more risks. Shape a stronger design.](../04_representation/working-with-ai/broaden-the-threat-model.html) · threat-map |
| WAI-08 | PO, EA, System Architect | 7 | [Find the pieces. Build only what is missing.](../04_representation/working-with-ai/compose-existing-capabilities.html) · capability-map |
| WAI-15 | System Architect, Development / QA | 7 | [One change. Where does it reach?](../04_representation/working-with-ai/trace-change-impact.html) · dependency-map |

### Validation and known limits

The [reconciliation report](../docs/project/implementation-spec-review-2026-12-14.md) records the requirement checks and discrepancies. Static inspection covered 61 current HTML pages, local assets/links/fragments and role routes; the shared controller checks covered all 94 main frames and the optional branch. Isolated regeneration by all three presentation generators reproduced the checked-in-workspace outputs without differences. Repository checks validate metadata and relationships.

These checks do not establish browser rendering, responsive layout quality, assistive-technology usability, reader comprehension, real Assistant execution or deployment. The subsequent PO story closes the ROLE-02 gap; external hosting and visual/reader verification remain outstanding.

## PO role-flow completion · 14 December 2026

The [author requested the missing PO story](../01_working/raw-notes/RN-20261214-002527-po-role-flow-picture-story.md). [Choose the change. Follow it through.](../04_representation/role-stories/po.html) now implements ROLE-02 through six frames: outcome and boundaries, field context, option selection, concrete agreement, delivery/evidence handoff and outcome-driven reconsideration. The existing role-story generator and PO entry provide it alongside the distinct Working with AI stories. Earlier audit findings describe the state before this addition; the requirement was implemented, not waived.

## Explanatory refinement · 14 December 2026 · what changes in the work

The [author selection](../01_working/raw-notes/RN-20261214-161346-constraints-change-and-human-focus.md) adds EXPL-06 and AI-08–09. Overview now introduces deeper examination becoming part of everyday work. The [role-change registry](../04_representation/roles/changes.json) provides distinct constraint, possible change and next human focus for all ten roles; the catalog generator places it inside Working with AI. Nine interaction openings were strengthened while four existing openings already carried a concrete constraint. No frames or roles were added, and all 94 main frames remain.

Role wording is editorial synthesis of the reviewed [benefit inventory](../02_analysis/observations/OBS-20261213-231349-ai-interaction-benefit-inventory.md) and the selected explanatory direction. The framing does not assert measured time savings, that all organizations share the baseline, or that AI removes the need for knowledge maintenance, human testing and judgment. Role-flow stories remain focused on responsibilities and handoffs.

## 14 December 2026 · Discovery playback detail (WAI-03-04)

The [Discovery story](../04_representation/discovery/README.md) shows two changes. Across frames, AI broadens exploration from 50 → 15 → 5 to 100 → 50 → 30. Within each frame, the [nested funnel](../01_working/raw-notes/RN-20261214-175143-discovery-nested-funnel.md) shows Ideas → Research → Experiments as successive subsets. Count bulbs to read volume. Tier widths show sequence only.

From frame five, [persona screening](../01_working/raw-notes/RN-20261214-174723-discovery-dim-set-aside-ideas.md) leaves 15 of the 30 experiment bulbs colored and dims the other 15 in place. Show two human test slots separately. All counts are fictional. The optional branch explores one rejected idea.

## 14 December 2026 · reuse and feedback (TOP-03)

End About this exploration with the [invitation to adapt and share](../01_working/raw-notes/RN-20261214-184347-exploration-feedback.md). Link to GitHub Discussions for voluntary feedback. Credit Sachiko Kijima and link CC BY 4.0 in the landing footer for original text and diagrams. See the [reuse notice](../README.md) for scope.
