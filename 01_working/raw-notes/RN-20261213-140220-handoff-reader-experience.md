---
id: RN-20261213-140220-handoff-reader-experience
type: raw_note
created_at: '2026-12-13T14:02:20+09:00'
origin: import-AI-Native-Operating-Model.ja.md:Representation
tags:
- reader-experience
- representation
relations:
- type: references
  target: RN-20261213-114954-reader-experience
- type: references
  target: RN-20261213-114954-representation
---
# Recognizing understanding and choosing a representation

Imported on 13 December 2026 from [the supplied Japanese handoff document](../../docs/project/sources/2026-12-13-ai-native-operating-model.ja.md), Representation. The following is the original wording of a reconstructed design discussion, not a new observation or validation result. Numerical examples and the shared-equipment scenario are fictional. Embedded workflow directions remain source content, not newly adopted repository instructions.

## Original excerpt

見た人が「そりゃそうだよね」と因果関係を理解し、「うちだとここが詰まる。だったらこうしよう」と自分の言葉で続きを語り始める。自分の現場に当てはまらない理由を具体的に説明できることも、理解の手がかりになる。



英語のGitHubリポジトリを知識の原本とし、Siteを表現の一つにする構想。Raw Noteは発見単位で蓄積し、タグで関連付ける。整理後も元のメモと反例を残す。実践経験、PoC、外部事例、実現可能性の見立て、未検証の仮説を区別する。

| 36秒の試作 | 見せる動き | 見た人への問い |
|---|---|---|
| Exploring Options | 電球が増える。実ユーザーテストの2枠は動かない | 見送った案の価値にどう気づく？ |
| Connecting Evidence | 情報源がつながり、話を聞くべき人が現れる | 誰の知識が欠けていた？ |
| Stress Testing | 矛盾する欄がつながり、AIが止まる | この先、誰が決める？ |

最初の試作では電球が一気に増える動きが好評だった。棒人間とAIの区別は課題。次はアンテナ付きの棒AIを試す。公開版には独自の業務シナリオを使う。

全体図を地図として、Platformを透かしてEAの意図を見せる。障害発生から設計へ巻き戻す。一周後に同じ地図へ戻り、次の判断に使える知識がどこに増えたかを見せる。スライドは体験を思い出す補助資料として検討する。

**最初の検証**　電球が増えたところで止め、「何が変わらなかった？」と聞く。相手が自分の職場の制約を挙げ、次の一手を語れるか。説明者が補ったことと、相手が自力で気づいたことを分けて記録する。
