---
id: RN-20261213-161526-security-human-first-threat-model
type: raw_note
created_at: '2026-12-13T16:15:26+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-03
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Preserve a human first threat model and its assumptions

13 December 2026 · supplied Security walkthrough · Scene 03

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 03. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 03　脅威モデルの初稿は人間が作る

Securityが進行し、夜勤担当者、PO、System Architect、開発者が一件の受け渡しを再現する。AIは関連する設計資料や業務記録の探索を補助する。最初の判断は参加者に委ねる。

> 「通知が届いてから機材を渡すまでの間に、変わり得るものを挙げてください」

現場からは「緊急の取り置き」、開発者からは「担当者の交代」、POからは「待機者の辞退」が挙がる。ここで参加者が合意した初稿を保存する。

- **守る対象**　緊急時の機材確保、利用者の情報、引き渡し判断の記録。
- **守りたい状態**　引き渡し担当者が現時点の利用可否を確認できる。必要な人だけが必要な情報を受け取る。
- **失敗の仮説**　取り置きの変更が担当者に届かず、古い案内を根拠に機材を渡してしまう。
- **初稿の対策**　通知内容が変わったら、元の受信者に訂正通知を送る。

初稿に穴があっても、誰がどんな前提で考えたかを残す。後で仕様が変わったとき、設計者自身が再検討の必要性に気づけるようにするためだ。
