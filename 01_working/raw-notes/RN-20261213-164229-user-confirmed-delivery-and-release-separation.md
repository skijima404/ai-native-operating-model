---
id: RN-20261213-164229-user-confirmed-delivery-and-release-separation
type: raw_note
created_at: '2026-12-13T16:42:29+09:00'
origin: conversation
tags:
- delivery
- intent
- selection
relations:
- type: references
  target: RN-20261213-163624-development-deployment-and-activation
- type: references
  target: RN-20261213-145259-purpose-demo-agreement-and-acceptance-capacity
---
# Clarify user confirmation before operational delivery and separate release from deployment

13 December 2026 · author clarification and limited reference check

## Author direction

The frequency of post-development user agreement remains unresolved, making the state represented by deployment ambiguous. For the current delivery account, the author intends to show changes that have passed user confirmation and are considered suitable for operation. Blue/green is suggested as a possible way to separate deployment from release, not a selected mandatory strategy.

## Original wording

> そう、これ明らかに「開発後のユーザーの合意形成はどの頻度か」があるので、デプロイが一体どういう状態のものかがちょっとわからないんですよね。
> ただし、おそらくここで表現したいのは、ユーザー確認後の本当に運用にのっけていいものだけですね。
>
> で、多分リリースとデプロイを切り離すために、Blue /Greenとかをやるんでしょう

## Terminology for this walkthrough

Treat production delivery candidates as user-confirmed and judged suitable for operation, while retaining other required technical, risk and operational conditions. Preview deployments used to obtain that confirmation remain a separate activity. Deployment means placing a version in its target environment; release/activation means making the agreed behavior available to the intended users. These are explicit working definitions for this account, not universal vocabulary or a fixed confirmation cadence.

## Limited external reference inspection

Inspected [AWS Blue/Green introduction](https://docs.aws.amazon.com/whitepapers/latest/blue-green-deployments/introduction.html) on 13 December 2026, sections Blue/Green Deployment Methodology and Define the Environment Boundary. No document version identifier was established. The source describes preparing a new version in a parallel environment and then switching production traffic after validation. It supports blue/green as an example of separating preparation from traffic cutover, not as evidence of user agreement or a solution to its cadence.

This was a focused terminology check of one primary source, not a comparison of deployment strategies or a validation of the operating model. No implementation or trial was performed. Blue/green does not by itself resolve business recovery for effects such as messages already delivered; that remains an existing source requirement.
