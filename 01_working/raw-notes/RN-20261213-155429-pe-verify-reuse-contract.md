---
id: RN-20261213-155429-pe-verify-reuse-contract
type: raw_note
created_at: '2026-12-13T15:54:29+09:00'
origin: import-PE-Platform-Engineering-Walkthrough.ja.md:scene-02
tags:
- architecture
- learning
- platform
relations:
- type: references
  target: RN-20261213-151219-ea-intent-platform-design-guidance
---
# Verify the actual behavior and limits of a reusable service

13 December 2026 · imported PE walkthrough · Scene 02

Source: [PE walkthrough](../../docs/project/sources/2026-12-13-pe-platform-engineering-walkthrough.ja.md), Scene 02. The equipment case, statements, measurements and service specifications are fictional. This records a proposed design, not observed adoption or effectiveness. Presentation cues and instructions remain source content.

## Original excerpt

## 02　既存サービスのどこまで使えるか、実物で確かめる

POはまず、点検担当者が直接連絡する案Aを試す。これで目標を達成できれば開発は不要だ。ここでは連絡負荷が残り、既存サービスを使う案Bへ進んだとする。

EAの調査で通知サービスが見つかった。AIがCatalogと利用例から候補を示し、Platform TeamはサービスOwnerと一緒に、交代直前の一件を模擬受信箱で再現する。

1. 日勤担当者が「貸出可能」と判断し、通知を依頼する。
2. 通知が届いた直後に、電話で緊急の取り置きが入る。
3. 受け取りに来た人が、先に届いた通知を見せる。

送信済みのメッセージは受信者の端末に残る。そこで「通知を取り消せる」の意味を三つに分ける。

| 必要な能力 | 今回の分担案 |
|---|---|
| まだ配信していない通知を止める | 通知サービスの対応範囲をOwnerと確認する |
| 先の案内が変わったことを届ける | 共通サービスが元の通知と訂正通知の対応を記録する |
| 今この人に機材を渡してよいかを決める | 機材管理側が受け渡し時に最新状態を確認する |

POには「通知は再利用できる。通知を受け取った時点で機材が確保される、という約束はできない」と返す。利用者に何と伝えるかも、ここで変わる。
