---
id: RN-20261213-140220-implementation-intent-drift
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 07
tags:
- intent
- roles
- traceability
relations:
- type: references
  target: RN-20261213-114954-judgment
- type: references
  target: RN-20261213-134404-traceability-as-context
---
# Route implementation drift to the responsible decision owner

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 07. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 07　実装から意図のずれを見つける

利用者はデモで仕事の変化を確認する。並行して、週次を仮の頻度としてAIがコード、構成、IaCから実際の構造をたどる。小さな変更の累積で、当初の判断から離れていないか。前回との差、根拠、影響、未確認点を示す。判断記録自体が古い可能性も残す。

| 何が揺らいだか | 再判断を依頼する相手 |
|---|---|
| 業務目的・受入条件 | PO、必要に応じてBusiness Owner |
| Vision・Principles | EAとSolution Architect |
| 実装構造・ADR | Solution / System Architectと開発チーム |
| 対策やリスク受容の前提 | SecurityとRisk Owner |
| 繰り返す例外・標準経路の不足 | EAとPlatform Team |
