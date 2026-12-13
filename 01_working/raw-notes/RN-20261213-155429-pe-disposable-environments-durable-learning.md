---
id: RN-20261213-155429-pe-disposable-environments-durable-learning
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-05
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Provide disposable experiments while preserving learning

13 December 2026 · imported PE walkthrough · Scene 05

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 05. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 05　実験は片付け、学びは残す

POが実ユーザーに見せられるのは2案。開発チームは「本人だけに通知」と「交代先にも通知」を別ブランチで試す。Platform Teamは比較の条件を揃える。

1. 二つのブランチに、同じ架空の勤務表、点検記録、電話取り置きのシナリオを渡す。配信先はそれぞれの模擬受信箱に限定する。
2. AI Personaが先に操作する。POは推奨案に加え、AIが見送った案も人間に見せる。
3. 利用者の反応、予測との差、受入条件、試行したバージョンを環境外に残す。
4. ブランチ終了時に環境と一時権限を片付ける。両方のコードを破棄しても、次の実装で同じ状況を再現できる。

**画面の動き**　二つの試行環境が並ぶ。デモが終わると環境が消え、「交代直前の通知は誰が拾う？」という問いと再現用のシナリオが残る。
