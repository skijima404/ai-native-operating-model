---
id: RN-20261213-140220-disposable-implementation
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 06
tags:
- discovery
- judgment
- learning
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Agree on behavior while keeping implementations disposable

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 06. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 06　動くものを使って合意する

POと利用者がBusiness Goal、KPI、スイムレーンや未来の業務マニュアルで責任分界と例外時の動きを合わせる。後戻りが難しい判断を先に扱う。変更が容易なら実装を試作と兼用し、実物のデモで詳細を決める。

仮説ごとにブランチと隔離したPreview環境を用意する。AI Personaが業務シナリオをたどり、人間が評価する候補を絞る。案Aの業務フローと案Bの操作性を採用して、どちらのコードも破棄してよい。合意した振る舞い、受入テスト、棄却理由を先に残す。

人がレビューできる変更量と、利用者が習得できる変更量は別々に観察する。実装できた機能を一度に届ける必要はない。

**Raw Noteに留める仮説**　標準UIは業務の概念や状態遷移を学ぶ教材にもなる。習熟した人は個別UIやAgentを選ぶかもしれない。どの経路でも業務ルールが成立するよう、ドメインの判断をUIから分離する。権限差は明示する。
