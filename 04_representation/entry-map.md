---
id: REP-exploration-entry
type: representation
status: prototype
tags: [representation, reader-experience, intent]
relations:
  - type: renders
    target: ART-personal-exploration
  - type: references
    target: RN-20261213-200140-exploration-entry-map
  - type: references
    target: REP-discovery-bulbs
  - type: references
    target: REP-connecting-evidence
  - type: references
    target: REP-stress-testing
  - type: references
    target: REP-po-agreement
  - type: renders
    target: ART-explanation-and-page-structure
entry: index.html
---
# Shared exploration entry

Open [the visual entry map](index.html). It renders the [selected personal-exploration framing](../03_artifacts/personal-exploration.md) and responds to the [entry-point request](../01_working/raw-notes/RN-20261213-200140-exploration-entry-map.md).

The role landing page opens the [Product Owner page](roles/po.md), which links goals and AI capabilities to four illustrated picture stories:

- [Discovery](discovery/README.md): expand and filter ideas.
- [Connecting evidence](connecting-evidence/README.md): connect records and find relevant people.
- [Stress testing](stress-testing/README.md): identify tensions and decide a next step.
- [PO agreement](po-agreement/README.md): agree through a working example.

Each current story's PO overview control returns to the PO page, which links back to all roles. The PO card illustrations preview the story's visual anchors; opening a card replaces the role page with the selected story. The selected framing stays consistent. No mandatory reading or delivery sequence is implied. The current catalog expansion provides ten role views and 26 shared case pages; four cases also have picture stories.

The entry is static, self-contained HTML with inline vector illustrations. No network dependency, build or data collection is required. Open the file locally with its sibling story directories, or serve `04_representation` as a static site. No external publication has been performed.

## Verification

Repository structure/link checks and all four story script syntax checks passed. Browser testing opened each of the four entry links and used its Map control to return to the shared entry. A narrow-panel screenshot was inspected; the cards stack at smaller widths. Reader comprehension and a complete device matrix remain untested.

## 13 December 2026 · role-first navigation

The [author decision](../01_working/raw-notes/RN-20261213-205542-role-entry-po-page.md) changes the entry from a direct scene grid to roles. Product Owner is the first implemented role page; future role names are non-interactive labels. Existing story content remains shared.

## 13 December 2026 · all catalog roles available

The [catalog navigation descriptor](roles/catalog-navigation.md) records the current ten-role entry and shared case pages. The earlier PO-only state above is historical. The landing page now uses shared local CSS, with no runtime data loading.

## Current top-page structure

The [current navigation descriptor](roles/catalog-navigation.md) records implementation of the adopted three-part structure. Overall Idea precedes the role map, whose role names are the only table links, followed by About this exploration. Marks are noninteractive; case drilldowns and duplicate role shortcuts are removed. Earlier dated descriptions remain historical.
