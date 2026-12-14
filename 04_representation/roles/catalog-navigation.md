---
id: REP-catalog-role-navigation
type: representation
status: prototype
tags: [representation, roles, reader-experience]
relations:
  - type: renders
    target: ART-personal-exploration
  - type: references
    target: OBS-20261213-210145-role-use-case-inventory
  - type: references
    target: RN-20261213-210718-catalog-role-navigation
  - type: references
    target: RN-20261213-211141-phase-role-overview
  - type: references
    target: RN-20261213-211432-compact-role-landing
  - type: renders
    target: ART-explanation-and-page-structure
  - type: references
    target: RN-20261213-225650-implement-page-structure
entry: ../index.html
---
# Catalog-based role navigation

The [role landing page](../index.html) provides ten entries into the [working catalog](../catalog/README.md). This renders the accepted personal-exploration framing with source-linked proposals; it does not adopt the catalog as operating policy or establish effects.

## Role pages

- [Product Owner](po.html): preserves the four illustrated cards and adds the full catalog view.
- [Business Owner](business-owner.html)
- [Champion / Value Architect](value-architect.html)
- [Field staff / Users](field-users.html)
- [Enterprise Architect](enterprise-architect.html)
- [Solution / System Architect](solution-architect.html)
- [Security / Risk Owner](security.html)
- [Platform Team](platform.html)
- [Development / QA](development-qa.html)
- [Operations / SRE](operations-sre.html)

Each role shows lead-view cases first and collaborating cases in an expandable section. Each card opens a shared case page with intended goal, AI support, human judgment, handoff, organizational question and links to participating roles. Related cases and sources are expandable. Cases with existing picture stories link to those stories; their existing PO overview return remains explicitly labeled. Other cases have readable details, without suggesting a picture story exists.

Role groupings are navigation aids, not staffing or accountability decisions. Working concepts, visual prototypes and unexecuted validation proposals retain the catalog's status distinctions. Editorial AI applications and the optional Discovery rejection branch retain their limits.

## Maintenance

Edit [catalog.json](../catalog/catalog.json), then run `python3 scripts/build_catalog_pages.py`. The generator writes the landing page, nine new role pages, the marked catalog section in the PO page, 26 shared case pages and shared CSS. Existing picture-story assets are not used as production implementations. Output uses static links and native HTML disclosure controls, supports direct local opening and requires no network, JavaScript or runtime build.

## Verification

Static navigation checks cover every role and case, source paths, anchors, status counts and generator repeatability. Repository checks validate metadata and local connections. Browser inspection of the local file was blocked by the browser URL policy; visual rendering and interactive browser behavior were not verified in this update. No external publication occurred.

## Phase and role overview

The landing page places a role-by-phase table above “Start with your role.” It derives participation from catalog role memberships, with editorial grouping of existing stage labels: Frame and Discover; Plan and Agree; Design; Build, Review and Verify; Deliver; Operate; Learn. Enable, Govern, Handoff check and Validation proposal appear under Across phases. Multi-stage cases can appear in more than one column. This grouping is navigation, not a new claim about lifecycle order or required staffing.

A filled marker means at least one case uses this role as a lead reading view; an outlined marker means collaborating cases only. Counts describe matching cases, not staffing levels or effort. Opening a marker exposes the exact cases; the row label opens the role page. Empty cells mean no catalog mapping, not absence of real-world participation. A learning-return line makes iteration explicit. Native disclosures support keyboard operation; the table scrolls horizontally with pinned role labels on narrow screens. Browser rendering remains unverified due to the previously encountered local-file browser policy.

## Compact landing refinement

The map remains visible. Below it, compact role shortcuts replace large role cards; role descriptions remain on the destination pages. The hero and table spacing are reduced without removing markers, and map interpretation details use a disclosure. Styles are scoped to the landing page.

## Other-role picture stories

Nine role pages now feature a [six-frame story](../role-stories/README.md) before their case list. The generator reads the shared story registry and case pages link both primary and additional role perspectives. Thirteen stories cover eleven catalog cases. Source extraction status and hypothetical effects remain distinct from this presentation availability.

## Outcome-oriented role missions

Each role now begins with [three missions](missions.md), generated from `missions.json`, before the stories and case list. These express purposes in this exploration and retain separate decision authority within grouped role views.

## Current composition · three-part specification implemented

This section supersedes earlier descriptions of catalog lists and clickable phase cells in this descriptor. The landing page now presents Overall Idea, the role/phase map and About this exploration. Noninteractive filled/outlined marks replace cell counts; only role names link within the table. The duplicate role-shortcut list was removed. The horizontal scroll region remains keyboard-focusable for access on narrow screens.

All ten role pages use exactly Your mission, Your role in the flow and Working with AI as their main sections. PO's four original illustrated interaction cards are preserved in `po-ai-cards.html`, a source fragment read by the generator. The nine existing role stories remain role-flow content. Missing dedicated PO role-flow and non-PO interaction stories are explicitly marked as still to come; role-flow stories are not relabeled to fill that gap.

The reader-facing label and facilitator story now say Change Agent, with missions about purpose, people, trials and learning. Existing `VA` identifiers and `value-architect.html` URLs remain compatible; historical source notes and the repository catalog retain their recorded terminology. The page footer provides a local repository README route, without assuming a remote publishing URL.

Full catalog sections were removed from role pages; all 26 case pages, catalog source records and detailed README remain available to repository readers. No new interaction stories were invented in this alignment. Thus TOP-01–03, ROLE-01–03 structure, NAME-01 and REPO-01 are implemented; complete role-specific AI-story coverage under AI-01 remains pending. The four existing PO interaction stories retain their role-specific intended goals.

Static checks verified the exact role section headings/order, ten role links and no links or disclosure controls in table cells, preserved PO illustrations, catalog availability, local targets and repeatable generation. Repository checks passed. Browser layout verification remains unperformed under the previously encountered local-file restriction.

## WAI-01 and WAI-02 shared interaction pages

EA and System Architect now each have two cards in Working with AI. Both enter the same [shared interaction pages](../working-with-ai/README.md), with role-specific card titles and intended benefits. The page itself shows both viewpoints in parallel. Other seven non-PO roles still explicitly lack dedicated interaction stories; the PO role-flow gap remains. Existing role-flow and PO interaction stories are unchanged.

## 13 December 2026 · shared-story coverage expanded

[Three further shared interactions](../working-with-ai/README.md) add WAI-12 for SA/Security, WAI-17 for Ops/Development and WAI-18 for PO/Business Owner. The generator filters each story's role membership and uses its role-specific title and benefit. PO retains the four original illustrated entries. Change Agent, field staff and Platform retain explicit pending interaction coverage. The phase/role map and role-flow stories are unchanged.

## 13 December 2026 · complete role coverage and uniform interaction cards

All ten roles now have AI-interaction entries. WAI-05 connects PO and Change Agent at the original Connecting Evidence URL; WAI-07 connects PO and Field staff at the original PO agreement URL. WAI-09 connects Platform and Development. All current PO cards now come from the shared registry, including Discovery and Stress Testing; the original card fragment is retained only as historical source. Scene URLs and role labels remain stable. The [shared composition](../working-with-ai/README.md) records sources, editorial changes and retained earlier prototypes.

## 13 December 2026 · Threat Modeling entry

Security and System Architect now also link to [WAI-11](../working-with-ai/broaden-the-threat-model.html), with distinct card benefits. Its evolving threat map uses the shared controls and parallel viewpoints.

## 13 December 2026 · capability composition entry

PO, EA and System Architect now link to the same [WAI-08 composition story](../working-with-ai/compose-existing-capabilities.html), with role-specific benefits. The [WAI-17 timeline](../working-with-ai/reconstruct-one-incident.html) retains its Ops and Development routes.

## 13 December 2026 · change-impact entry

System Architect and Development now link to [WAI-15 change-impact analysis](../working-with-ai/trace-change-impact.html), with role-specific coordination and verification benefits.

## 14 December 2026 · PO role-flow coverage

The [PO role-flow story](../role-stories/po.html) now replaces the pending message in the PO page’s Your role in the flow section. All ten roles have dedicated role-flow stories; Working with AI entries remain separate.

## 14 December 2026 · constraint, change and human focus

The [selected explanatory refinement](../../01_working/raw-notes/RN-20261214-161346-constraints-change-and-human-focus.md) adds a compact introduction inside Working with AI on all ten role pages. [changes.json](changes.json) supplies a role-specific headline, constraint, possible AI-enabled change and next human focus. The [reviewed benefit inventory](../../02_analysis/observations/OBS-20261213-231349-ai-interaction-benefit-inventory.md) supplies the earlier role/use-case context. These are editorial proposals, not measured organizational baselines. The generator preserves exactly three main sections and all existing story routes. Update the registry and rerun build_catalog_pages.py to maintain these introductions.
