---
id: RN-20261213-161526-security-knowledge-purposes
type: raw_note
created_at: '2026-12-13T16:15:26+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-00
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Separate early risk screening knowledge from threat-model assistance

13 December 2026 · supplied Security walkthrough · Scene 00

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 00. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 00　平時に二つの知識を育てる

「守りたい状態」はEAと共有する。例えば「共有資産の利用可否を、権限のある人が最新の状態に基づいて判断でき、その理由を後から確認できる」。この原則をArchitecture Visionの下に置く。

セキュリティチームが継続的に育てる知識には、二つの用途がある。

| | Security Failure Model | Threat Modeling Assistantの参照知識 |
|---|---|---|
| 使う場面 | 企画の段階から、詳しく見るべき箇所を選ぶ | 人間が作成した脅威モデルを検証する |
| 蓄積するもの | 守るべき状態、失敗の兆候、構造的な原因候補の関係 | 公開事例、組織内で検証した事例、推奨対策とその適用条件 |
| AIに求める出力 | リスク仮説、判断材料の不足、確認先 | 初稿の盲点、根拠、今回にも当てはまるかを確かめる問い |
| 人間が決めること | 調査の深さ、専門家の関与 | 対策の選択、検証方法、残るリスクの扱い |

事例には出典、対象条件、確認日、公開範囲を付ける。未検証のメモと、レビューに使える知識を区別する。特定の業務で起きた事象を他部署にも適用する前に、共通する条件を確認する。
