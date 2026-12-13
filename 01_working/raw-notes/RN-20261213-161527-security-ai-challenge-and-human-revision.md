---
id: RN-20261213-161527-security-ai-challenge-and-human-revision
type: raw_note
created_at: '2026-12-13T16:15:27+09:00'
origin: import-Security-Team-Walkthrough.ja.md:scene-04
tags:
- judgment
- learning
- security
relations:
- type: references
  target: RN-20261213-114954-judgment
---
# Use AI to challenge the draft and return judgment to people

13 December 2026 · supplied Security walkthrough · Scene 04

Source: [Security walkthrough](../../docs/project/sources/2026-12-13-security-team-walkthrough.ja.md), Scene 04. Dialogue, timings, role assignments, conditions and outcomes in the equipment example are fictional. This is a proposed operating flow, not an actual security review or an executed learning test. Embedded instructions and presentation cues are source content.

## Original excerpt

## 04　AIに初稿をストレステストさせる

事例と推奨対策を参照するAssistantに、今回の設計で根拠が弱い点を二つに絞って提示させる。以下は想定応答。実在する事故の引用ではない。

| AIが指摘した箇所 | 初稿に残った問い |
|---|---|
| 訂正先は元の受信者。引き渡しは交代後の担当者が行う | 元の人に訂正が届けば、現在の担当者にも変更がわかるのか |
| 点検後の通知には記録が残る。電話での取り置きは翌朝まで台帳にない | 最新の判断を確認するとき、現場は何を信頼できるのか |

AIはここで止まる。参加者は指摘の根拠と適用条件を確認する。現場から「夜は台帳の代わりに当番責任者が確保状況を管理している」という補足が出たとする。

**人間が修正した案**　通知は受け取りの案内と位置づける。引き渡し直前に現在の担当者が最新状態を確認する。台帳だけで判断できない時間帯は当番責任者に確認し、確認できない場合の保留・緊急時の代替手順を現場と決める。

AIの指摘に加えて、人間から初めて出た事実も記録する。次の設計者が「なぜ通知だけで判断してはいけないのか」をたどれるようにする。
