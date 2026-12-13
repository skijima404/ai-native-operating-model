---
id: RN-20261213-163624-development-green-tests-and-escalation
type: raw_note
created_at: '2026-12-13T16:36:24+09:00'
origin: import-Development-CICD-Walkthrough.ja.md:scene-04
tags:
- delivery
- intent
- learning
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Escalate changed assumptions even when tests pass

13 December 2026 · supplied development walkthrough · Scene 04

Source: [development walkthrough](../../docs/project/sources/2026-12-13-development-cicd-walkthrough.ja.md), Scene 04. This is a fictional equipment scenario and proposed workflow, not a completed trial, actual incident or observed effect. Presentation prompts and embedded instructions remain source content. Original wording is retained; local navigation links are normalized.

## Original excerpt

## 04　テストが緑でも、人を呼ぶとき

変更前は「現担当者」、変更後は「当番グループ」が通知先になっている。テストデータではどちらも一人なのでテストは通った。AIが変更とリスク受容記録の食い違いを報告したとする。

> 確認できたことは宛先の定義変更。未確認なのは、実際のグループに交代済みの人が含まれるか。従来の受容範囲で配信できるかは判断できない。

開発者が複数人の勤務表で再現し、POが業務上必要な相手を明確にする。受容範囲が変わるならSecurityとRisk Ownerに戻す。共通Templateに由来するならPEが他の利用先を調べる。

週次のAI-EAレビューでは、個々の変更が積み重なって判断の主体や責任分界が移動していないかを見る。重大な疑義は変更時点で扱う。
