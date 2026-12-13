---
id: RN-20261213-161527-security-changing-risk-assumptions
type: raw_note
created_at: '2026-12-13T16:15:27+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-07
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Review working behavior and cumulative changes against accepted risk

13 December 2026 · supplied Security walkthrough · Scene 07

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 07. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 07　動くものを見て、設計の前提を問い直す

デモでは、通知が届いた直後に緊急の取り置きを入れ、その直後に担当者を交代する。テスト用の機材と模擬受信箱で、利用者、現場、開発者が同じ事象を見る。

- **利用者**　最初の案内が変更されたことに気づけるか。
- **担当者**　今、機材を渡してよいか判断できるか。判断できなければどこに戻すか。
- **開発者**　最初の通知と、その後の判断変更を関連付けて説明できるか。

CI/CDは決めた条件を変更ごとに検証する。週次のAIレビューでは、個々の変更をまたいで、脅威モデルやリスク受容の前提と、コード・構成・権限の現状を照合する。重大な懸念は週次を待たずに扱う。

例えば「引き継ぎ先への通知」が「部署全員への通知」に広がった場合、対象者の定義、根拠となる過去の判断、変更箇所、未確認事項をまとめてSecurityとPOへ戻す。受容範囲を超えるならRisk Ownerが再判断する。
