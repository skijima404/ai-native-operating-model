---
id: RN-20261213-140220-risk-led-review-scope
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 04
tags:
- architecture
- governance
relations:
- type: references
  target: RN-20261213-114954-architecture
---
# Use risk hypotheses to scope architectural review

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 04. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 04　リスク仮説から調べる範囲を決める

1. EAがFailure Modelを使って成功条件から症状、原因候補へ遡る。例えば初日の安定稼働を脅かす容量不足と、既存連携先の把握漏れ。
2. 設計ガイドで対象を絞り、EAレベルの暫定的な想定を置く。例えば既存の予約APIを再利用する場合、交代時の集中に耐えられるか。
3. 担当者、実績、上限、未確認の前提を集める。業務側に許容できる待ち時間や代替手段を聞く。
4. EA・Security・System Architectが共同で判断し、詳細設計時に同じ想定を再検証する。

EAは高リスク案件に直接入り、通常はレポート精査と知識の更新に時間を使う。低リスク判定も抽出確認する。AIによるTarget Architecture候補の生成は将来仮説として扱う。
