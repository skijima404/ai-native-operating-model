---
id: RN-20261213-140220-risk-understanding-practice
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 05
tags:
- judgment
- learning
- threat-modeling
relations:
- type: references
  target: RN-20261213-114954-judgment
- type: references
  target: RN-20261213-114954-rough-first-draft
---
# Preserve opportunities to understand risk

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 05. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 05　人間がリスクを理解する機会を残す

脅威モデリングは人間が初稿を作る。AIは既知の事例や対策との照合で、見落としを問い返す。Securityと設計者が分析を更新し、権限のある人が残存リスクを受容するか判断する。

ここには成果物の品質に加えて、二つの目的がある。受容する人が影響を説明できること。後で仕様が変わったとき、設計者が「あの判断の前提が崩れた」と気づけること。数週間後に条件を変えたケースを提示し、再判断できるかを試したい。
