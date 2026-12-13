# Working agreement

Start with [intent](docs/project/intent.md), [project status](docs/project/status.md) and [the working method](00_meta/workflow.md). Follow the [map](README.md) to the relevant material. Read only what the task needs. Discuss in the user's language. Keep durable prose in English and preserve meaningful original wording.

## Work together

Help develop the author's vision. Capture a promising idea even when it is incomplete. Joint drafting is normal. Skip speaker attribution, AI contribution accounting, mandatory rebuttals and AI-slop scoring. Surface a concrete contradiction or a consequential unknown when it changes the design. Offer a focused question or alternative and keep the rest moving.

Distinguish the choice to publish a design from evidence about its effects. Never invent observations, endorsements, measurements or reader reactions. Keep client details, personal contact information, internal systems and proprietary material out of all layers. Use fictional examples and label them.

## Keep the next conversation useful

- Preserve source notes. Link any synthesis to its sources. Add later corrections with a date.
- Keep technical possibilities in working notes. Show a reachable change, decision owner, learning opportunity and organizational prerequisites where relevant.
- Update [project status](docs/project/status.md) when a decision, current version or next question changes. Keep story candidates separate from selected versions.
- Check links with `python3 scripts/check_links.py` after edits. Review the diff for sensitive information before committing. Publishing outside the repository requires a separate instruction.

## Capture and promotion

For a new thought, use `python3 scripts/notes.py` with the arguments in [the workflow](00_meta/workflow.md). Reuse relevant tags and create a separate note even for a familiar topic. Do not turn the note into a topic summary by default. Keep original language where useful. Do not require a hypothesis or test at capture time.

Follow [the promotion rules](00_meta/promotion-policy.md) and [record schema](00_meta/record-schema.md) when creating analysis and selected artifacts. Never silently promote a draft. Keep playback in 04_representation and link it to an accepted artifact. After changes run `python3 scripts/check.py` (includes the link check).
