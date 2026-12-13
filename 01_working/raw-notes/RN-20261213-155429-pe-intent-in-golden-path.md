---
id: RN-20261213-155429-pe-intent-in-golden-path
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-04
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Embed intent in a usable Golden Path with durable enforcement

13 December 2026 · imported PE walkthrough · Scene 04

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 04. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 04　EAの意図をGolden Pathに組み込む

開発者がCatalogで「判断記録を伴う通知」を選び、サービスのOwnerと用途を指定する。Coding Agentも同じ操作をPlatform APIから依頼できる。ここでPlatformを半透明にして、裏側で何が起きたかを見せる。

| 組織の意図 | Golden Pathに組み込むもの | 確かめ方 |
|---|---|---|
| 判断を追跡できる | Software Templateに判断IDと通知IDを関連付ける処理例を用意 | 一件の通知から根拠となった判断まで戻る |
| 権限を超えた操作を防ぐ | 実行主体と委譲範囲をPlatform APIと業務APIで確認 | 権限外の操作を拒否するテストを両経路で実施 |
| 運用責任がわかる | サービスIDとOwnerをCatalogに登録し、必要な構成情報をCMDBに連携 | デプロイ後も稼働版と担当者を特定できるか確認 |
| 障害を調査できる | 計装、変更履歴、調査先へのリンクを初期設定 | 模擬障害で待ち時間の発生箇所を区別できるか確認 |

### AIに任せる範囲をどう決めるか

- **選択を委ねる**　達成したいOutcome、成功条件、制約を伝え、試作するUIや内部の実装方法は選べるようにする。
- **標準を案内する**　推奨構成、採用理由、適用条件を示す。合わないときは代替案と根拠を持って相談できる。
- **実行時に強制する**　本番への送信権限や必須の承認条件は、Agentが指示を読み落としても有効にする。

Templateを生成した後もコードは変わる。CIで契約を検証し、実行時にも必要な制約を適用する。判断に迷った人はCatalogから設計判断と例外の相談先へ戻れる。
