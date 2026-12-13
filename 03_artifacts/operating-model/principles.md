---
id: ART-delegation
type: artifact
status: accepted
tags:
- delegation
- judgment
relations:
- type: adopted_from
  target: OBS-20261213-114954-delegation-gaps
- type: references
  target: PAT-20261213-114954-preserve-practice
scope: Operating model design principles
decision: 2026-12-13 project direction retained during migration. Preserve judgment
  when choosing what to delegate.
limits: The principle is a design choice. Effects of particular learning practices
  remain open.
revisit: Reconsider the division of work when learning opportunities or tools change.
skip_reason: A normative choice needs no claim of measured outcomes. The proposed
  practice remains separate.
---
# What can we delegate, and what should we delegate?

A team may have the tools to produce a complete assessment and still have good reasons to ask a person to start it. Separate three questions for each decision.

| Question | What to examine |
| --- | --- |
| What could AI do under favorable conditions? | Describe the task, assumptions and evidence. Keep speculative possibilities in [working notes](../../01_working/raw-notes/RN-20261213-114954-delegation.md). |
| What can this organization support today? | Check data quality, ownership, process, access and skills against a recent case. |
| What should the team delegate? | Weigh the value gained against the consequences of error and the practice future decision makers need. Name the accountable person. |

## Give each gap a reason

An outdated configuration management database (CMDB) may prevent a team from tracing dependencies. For one service, compare the recorded relationships with what operators observed during an incident. Identify who can correct the records and what event should trigger an update.

A team may also choose to keep the first assessment in human hands. If that step develops judgment, removing it creates a new design question. Where will people practice forming and defending an independent view?

Both conditions can coexist. Better records may support more delegation while the team keeps the same human decision rights. Another team may already have a reliable way to teach that skill.

## Keep the organization capable of deciding

For each consequential decision, show who forms a hypothesis, what AI contributes, who can challenge the result and who owns the outcome. Follow the decision into operations. Identify what would reopen it and where that evidence goes.

Show readers a reachable change with explicit prerequisites. Revisit the division of work when tools, evidence or learning opportunities change. A useful practice can change while the reason for it endures.

[Walk through a threat modeling example](../../01_working/storylines/threat-modeling.md)

## Basis

This direction draws on [what people still need to practice](../../01_working/raw-notes/RN-20261213-114954-judgment.md) and the [delegation thought experiment](../../01_working/raw-notes/RN-20261213-114954-delegation.md). The [two-team comparison](../../02_analysis/observations/OBS-20261213-114954-delegation-gaps.md) illustrates the distinction.
