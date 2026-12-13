---
id: RN-20261213-155429-pe-developer-value-stream
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-01
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Observe the developer Value Stream separately from business outcomes

13 December 2026 · imported PE walkthrough · Scene 01

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 01. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 01　もう一つのValue Streamを描く

POが現場で返却票を見ている間に、Platform Teamは開発者の隣に座り、「既存の通知を一度試すところまで、いつものやり方を見せてください」と頼む。

| 開発者がしたいこと | 観察したつまずき | 改善候補 |
|---|---|---|
| 通知機能を探す | 名前の似たAPIがあり、どれが現役かわからない | Catalogに用途、Owner、提供状況を載せる |
| 使えるか判断する | 「送信成功」が受付と受信のどちらを指すか不明 | 状態の意味と、保証できない範囲を例示する |
| デモする | テスト宛先の準備を別チームに依頼する | 隔離したPreview環境と模擬受信箱を提供する |
| 問題を調べる | アプリと通知基盤で別々のIDを検索する | 一件の依頼から関連記録をたどれるようにする |

**測る時計は二つある。** 機材の利用者が待つ時間と、開発者が検証を始めるまでに待つ時間だ。後者が短くなっても、前者が改善したかどうかはPOと現場が別に確かめる。

**画面の動き**　上段に機材の流れ、下段に開発者の作業を置く。セルフサービスを有効にすると下段の待ち時間が縮む。上段の時計はまだ動かさない。
