# From notes to a presentation

We adapt the [PEK promotion policy](https://github.com/skijima404/pek2026-value-stream-to-practice/blob/main/00_meta/promotion-policy.md) and [typed relations](https://github.com/skijima404/pek2026-value-stream-to-practice/blob/main/00_meta/relation-schema.md). The unit of capture is a thought. The unit of adoption is a scoped decision. A presentation can change independently of either.

## Capture a thought

Use Python 3.9+ with PyYAML installed via `python3 -m pip install -r requirements.txt` in a virtual environment. From the repository root:

```sh
python3 scripts/notes.py first-draft --tags judgment learning --text "When does a designer first have to explain a risk?"
python3 scripts/check.py
```

The agent handles filenames and tags. [Raw notes](../01_working/raw-notes/README.md) can be one sentence, a conversation excerpt or a jointly developed thought recorded at capture time. Retrospective synthesis adding a new claim belongs in Analysis. Add a file for a new thought even if its tags already exist. The JST timestamp records capture or migration. Imported records retain their old filename in origin. Keep the body and ID stable. To correct a note add a new one with a corrects relation and describe the correction. Regenerate the index with `python3 scripts/notes.py` after editing metadata. Tags support retrieval only.

## Promote by creating a linked record

1. Extract a bounded Observation from a note. Describe what was actually seen or recorded.
2. Create a Hypothesis Episode for a claim and a possible test. Record whether anything was tried and what remains unknown.
3. Describe a reusable Pattern. A single episode yields a proposed pattern only. Record limits or counterexamples when known.
4. Select an Artifact explicitly. Include scope, decision, limits and a reason to revisit it. For a storyline, cite the chosen candidate with derived_from and its analysis with adopted_from. A selection can present an untested idea as such.
5. Create a [representation](../04_representation/README.md) for playback. A renders link points to the selected artifact. Keep reference clips and early experiments separate.

See the [worked example](../02_analysis/README.md). Use a new file for each promotion. If a step adds no value, cite earlier sources and explain the omission in skip_reason. A draft story can start at any time in [working stories](../01_working/storylines/README.md). Keep prior candidates. When replacing a selection, mark it superseded, link its successor and update [project status](../docs/project/status.md).

## Metadata

Use the existing files as examples. Stable IDs use RN, OBS, HYP or PAT followed by YYYYMMDD-HHMMSS-slug for notes and analysis. ST, ART and REP use descriptive slugs. All use lowercase kebab-case tags. Relations point from the new record to an existing ID.

```yaml
relations:
  - type: derived_from
    target: RN-20261213-114954-rough-first-draft
```

Use references for context, supports or challenges for evidence, corrects for a scoped correction, supersedes or superseded_by for replacements. Do not infer validation from adoption. Human and AI authorship shares, evidence scores and mandatory rebuttals are outside this workflow. Before committing, check for identifying details, unsupported claims and broken links.

## Detailed promotion contract

Follow the [promotion policy](promotion-policy.md), [record schema](record-schema.md), and [relation semantics](relation-schema.md). Use the [templates](../templates/README.md). See the [adaptation record](upstream.md) for upstream provenance and exclusions, and the [proposed review alternative](review-proposal.md) for reducing reading effort.
