---
id: RN-20261213-140220-cross-role-learning-loop
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 10
tags:
- knowledge
- learning
- operations
- roles
relations:
- type: references
  target: RN-20261213-114954-day-two
- type: references
  target: RN-20261213-114954-architecture
- type: references
  target: RN-20261213-134404-sre-advisory-role
---
# Return operational learning to the next decision

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 10. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 10　次の案件で、何が変わったかを見る

| 運用でわかったこと | 受け手 | 次に更新するもの |
|---|---|---|
| 予約の空き時間は減ったが、夜勤の待ち時間が増えた | PO・現場 | 価値仮説、Persona、副作用を測る指標 |
| 複数案件で連携先の制限を見落とした | EA | Failure Model、設計ガイド、標準化の候補 |
| 受容時に想定した条件が変わった | Security・Risk Owner | 脅威モデル、対策、再評価条件 |
| リリース後にしか再現しない不具合があった | Development・QA | 実装、回帰テスト、受入条件 |
| 調査に必要な識別子が足りなかった | SRE・Platform Team | 計装、Template、Contextの登録手順 |

AIが共通点を抽出し、専門家が一般化できる範囲を判断する。観測事実、原因仮説、確認済みの知見を分ける。後知恵を避けるため、その時点で参照できた情報も保存する。

**Operating Model自体も検証する。** 局所的な工数削減の裏で、別の部署の待ち時間や育成負担が増えていないか。仮説が外れたら、情報の欠落、解釈、実行、測定、環境変化のどこに原因があったかを調べる。次のチームが同じ失敗を避けられたかまで追う。
