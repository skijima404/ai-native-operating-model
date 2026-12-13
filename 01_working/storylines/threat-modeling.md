---
id: ST-risk
type: storyline
status: draft
tags:
- risk
relations:
- type: derived_from
  target: RN-20261213-114954-judgment
- type: references
  target: HYP-20261213-114954-independent-judgment
---
# Who drafts the threat model?

**Working hypothesis · fictional case**

A product team wants support staff to export a customer’s case history. The team believes only the assigned agent can see the exported file. Who has checked what happens when the case changes hands?

## A possible sequence

1. **The designer writes a rough first draft.** “Only the assigned agent should see the history. I’m assuming assignment stays the same until the export finishes.” An incomplete draft is useful because it makes the assumption visible.
2. **AI challenges the draft.** “What happens if the case is reassigned while the export is being prepared?” The designer compares this question with the original reasoning and asks the support lead how reassignment works.
3. **The risk owner decides.** The team presents the evidence and remaining uncertainty. The authorized owner asks for a change, defers the release or explicitly accepts the residual risk. Record the reason and the conditions that would reopen the decision.
4. **Operations closes the loop.** A later change introduces overnight exports. The longer delay puts the original assumption back in question. The service owner brings it to design review and updates the shared review guidance.

## Where could your team start?

If nobody can identify the risk owner, take a recent release and trace who could have delayed it. If ownership is clear, try the sequence in one review. Keep the original draft and ask the designer which assumption changed and why.

## How would we know the practice helps?

Weeks later, present a different change and ask the designer to identify an assumption independently. Compare the reasoning with that of a team that reviewed an AI draft first. Look for recognition of changed conditions and a defensible decision. If another exercise develops the same judgment, reconsider the need for a human first draft.

This test is proposed. Its outcome is unknown. See the [original question](../raw-notes/RN-20261213-114954-judgment.md) and [design principles](../../03_artifacts/operating-model/principles.md).

[Compare two reasons for retaining a manual step](../../02_analysis/observations/OBS-20261213-114954-delegation-gaps.md) · [Return to the lifecycle](../../README.md)
