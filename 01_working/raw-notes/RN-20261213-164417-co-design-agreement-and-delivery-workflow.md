---
id: RN-20261213-164417-co-design-agreement-and-delivery-workflow
type: raw_note
created_at: '2026-12-13T16:44:17+09:00'
origin: conversation
tags:
- delivery
- intent
- selection
- workflow
relations:
- type: references
  target: RN-20261213-164229-user-confirmed-delivery-and-release-separation
- type: references
  target: RN-20261213-163623-development-hypothesis-branches
---
# Co-design human agreement and the technical delivery workflow

13 December 2026 · author clarification

Human agreement processes and technical mechanisms—branches, environments and deployment processes—need to be designed together. One possible arrangement is to keep changes on a branch until user agreement is obtained, then merge into main. This is an option, not a selected mandatory branching policy.

## Original wording

> 残しといた方が良いかもしれないのは、人間側の合意形成プロセスと、技術 (ブランチ、環境、デプロイメントプロセス etc) を組み合わせて設計しないといけないということです。
> やり方の一つとして、ユーザーの合意が得られるまでリポジトリはブランチで置いておき、合意が得られたらMainにマージするって可能性もありますしね。

## Scope and connection

The preceding clarification separated user confirmation, operational deployment and release. This statement adds that agreement may shape an earlier technical boundary, such as merge eligibility, rather than merely providing a final release gate. The design must keep clear which behavior/version users confirmed and how the technical progression reflects that agreement.

User agreement does not waive mandatory checks or itself authorize production rollout. Merge, deployment and release remain distinct decisions. Confirmation cadence, batch size, branch lifetime, test environments and the treatment of changes after confirmation remain open. Blue/green is still a possible deployment mechanism; it does not choose the human agreement process or branching strategy. No strategy has been compared or implemented here.
