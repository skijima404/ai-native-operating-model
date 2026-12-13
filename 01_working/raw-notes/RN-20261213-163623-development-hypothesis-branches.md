---
id: RN-20261213-163623-development-hypothesis-branches
type: raw_note
created_at: '2026-12-13T16:36:23+09:00'
origin: import-Development-CICD-Walkthrough.ja.md:scene-02
tags:
- delivery
- intent
- learning
relations:
- type: references
  target: RN-20261213-114954-day-two
---
# Keep learning when discarding hypothesis branches

13 December 2026 · supplied development walkthrough · Scene 02

Source: [development walkthrough](../../docs/project/sources/2026-12-13-development-cicd-walkthrough.ja.md), Scene 02. This is a fictional equipment scenario and proposed workflow, not a completed trial, actual incident or observed effect. Presentation prompts and embedded instructions remain source content. Original wording is retained; local navigation links are normalized.

## Original excerpt

## 02　仮説ごとにブランチを作る

PlatformのGolden Pathから模擬受信箱と同じ条件のテストデータを用意する。Coding Agentは本人だけに知らせる案と、交代先にも知らせる案を別々のブランチに実装する。

AI Personaは両方を操作し、予測と再現手順を記録する。POが人間に見せる2枠を選ぶ。AIの推奨案と、見送られた案を一つずつ。実ユーザーの反応を受けて、例えば「誰に引き継ぐかを担当者が確認できること」だけを採用する選択もある。

**デモでの採用とmainへのマージは別の判断。** 二つのブランチを捨てても、業務ルール、観察結果、受入テスト、捨てた理由は残す。継ぎ足しで責務が混ざったなら、更新したIntentから作り直す。
