---
id: RN-20261213-140220-investigability-by-design
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Scene 09
tags:
- evidence
- operations
- platform
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Design evidence that distinguishes competing incident hypotheses

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Scene 09. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

### 09　Day 2から逆算して設計する

予約処理が遅いとわかっても、連携先の遅延か、接続待ちか、直近の変更かを判別できるだろうか。設計時に競合する原因仮説を挙げ、区別に必要な証拠を決める。これをObservabilityの中で明示的に扱う設計観点がInvestigability。

- **事前に用意するContext**　共通IDでCMDB、サービスカタログ、依存関係、Owner、構成履歴、観測先を辿れるようにする。Golden Pathに登録・更新・廃止を組み込む。
- **実際の調査で集めるEvidence**　障害時点のバージョン、対象、時間帯を揃え、許可された範囲のMetrics、Logs、Tracesと変更履歴を照合する。
- **どこで判断を止めるか**　症状の確認と原因の立証を区別する。証拠が足りない場合は仮説と次の確認事項を示す。復旧後の確認も記録する。

テスト案として、原因を知らない担当者とAIが証拠から事象を再構成できるか試す。足りなかった情報と調査経路を次の設計に返す。
