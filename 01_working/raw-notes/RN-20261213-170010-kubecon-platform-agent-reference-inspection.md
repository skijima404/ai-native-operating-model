---
id: RN-20261213-170010-kubecon-platform-agent-reference-inspection
type: raw_note
created_at: '2026-12-13T17:00:10+09:00'
origin: conversation
tags:
- evidence
- knowledge
- operations
- platform
relations:
- type: references
  target: RN-20261213-163624-operations-context-and-evidence
- type: references
  target: RN-20261213-163624-operations-claim-gate
- type: references
  target: RN-20261213-163624-operations-next-investigation-learning
---
# Inspected reference for evidence-grounded platform investigation

13 December 2026 · supplied PDF inspection and author alignment statement

## Author direction

The author supplied `kubecon.pdf` while discussing the Ops flow and said:

> イメージはこれなんですよね

This identifies the presentation as the intended reference image for the investigation approach; it does not adopt every tool, implementation detail or authority rule shown in the deck.

## Source identification and inspection

Title: *Tools Are Not Enough for Platform Agents — Keeping context aligned without guessing*. Presenters: Dheeraj Kapur and Deepak Choudhary. The deck bears KubeCon + CloudNativeCon Japan 2026 branding. Supplied file: `kubecon.pdf`, 27 PDF pages; SHA-256: `695cbd4ef383b98c79a886a34216d1bf086d64c6be214f932be5fe3126f71f61`. Inspected on 13 December 2026. No public source URL or edition identifier was established.

Extracted text from the full PDF and visually inspected PDF pages 10–13, 17–18, 20, 22–23, numbered from 1. Images and slide layouts were used to inspect relationships not captured by text extraction. The PDF and screenshots were not copied into the repository; this record retains a bounded paraphrase without internal-system diagrams, sample tenant identifiers, contact information or raw incident logs.

## Findings by page

- **10:** graph relationships, metadata indexes/caches and access context inform a scoped query plan. Live systems supply event evidence. This is more specific than simply making a catalog available to an agent: expensive discovery work is prepared ahead of a live investigation.
- **11:** identify the affected subject, discover what each source can answer, query observations, align subjects/time windows, then recommend an operator action. Each step narrows or advances the investigation.
- **12 and 20:** metrics, logs and runbook/guidance discovery retain source-specific vocabulary and access rules. MCP supplies a common interface; authorization and evidence alignment remain explicit responsibilities. Access checks occur before live queries.
- **13:** an operator-facing result joins the operational question to the incident scope, traceable evidence and a bounded answer: what is confirmed, provisional, who acts next and how recovery will be checked.
- **17:** the recorded demonstration distinguishes correlated symptoms from a proven cause and pauses for additional scoped evidence. It does not authorize a corrective change merely by requesting more investigation.
- **18:** the demonstration then shows evidence supporting a causal chain and eliminating an alternative. Its terminal output still marks recovery confirmation as pending, despite a stronger slide caption about a confirmed cause. Treat these as distinct evidence states, not proof that recovery was completed in the material inspected.
- **22:** the metrics example prepares an index and graph offline so query-time discovery traverses a compact representation rather than repeatedly scanning the full live source. This is a reference architecture example, not a selected product stack for this repository.
- **23:** retain a verified investigation context and evidence path, reuse it, then expand. This provides an explicit model for cumulative operational learning.

## Applicability and limits

The source directly informs the Ops draft’s distinction between prepared context and live evidence, source-specific discovery/authorization, bounded conclusions and reusable investigation paths. It also makes a PE connection concrete: the capabilities and interfaces exposed to an investigating agent can carry discovery and access constraints.

This is inspection of a presentation and recorded demo output, not reproduction of the demo, observation of a live incident, or validation of the author’s operating model. No effectiveness measurements, independent counterevidence search or comparative study was conducted. The slides’ claims are not generalized into guaranteed causal inference or autonomous remediation.

The deck illustrates an implementable approach and reports a demonstration; the shared-equipment walkthrough remains fictional. The design-first Investigability requirements and the connection to PO outcomes are this repository’s adaptation, not claims that the deck proves that whole cycle.
