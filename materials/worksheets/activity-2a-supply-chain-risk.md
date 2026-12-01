# Activity 2A · Supply-chain risk scenarios

**15 minutes · Secure Support Desk**

In class form two pairs and a group of three. Assign designer/driver and reviewer/navigator. The group of three adds a recorder. Read your card for 2 minutes, draft an initial recommendation for 5, then rotate roles and challenge the recommendation for 5. In the last 3 minutes, each group reports a decision and one reason. In a pair, the designer also records.

**Solo route.** Read the worked example and all cards. Spend 3 minutes on each card, then compare the different sources of risk for the remaining time. Ask whether ordinary application tests observe the risk, which evidence is missing and who can approve the next step. Request the separate exemplar after your attempt.

## Worked example

A team rebuilt an image from a mutable base tag and got a different OS package set. Unit tests passed. The registry digest changed even though the application commit did not. The reviewer could hold approval while comparing the image changes, reviewing provenance and running an appropriate OS dependency inventory. Pinning a reviewed digest improves repeatability and a scheduled update process prevents the pin becoming stale.

## Scenario cards

| Group | Scenario facts | Task |
|---|---|---|
| Pair 1 · Newly disclosed package vulnerability | An internal tool uses Jinja2 3.1.5 to render templates contributed by staff. A Jinja sandbox advisory affects versions through 3.1.5, and 3.1.6 fixes it. Existing tests cover template output, and support staff can author templates. | Assess exposure, explain what ordinary tests cover and propose a version and test decision. [Maintainer advisory](https://github.com/pallets/jinja/security/advisories/GHSA-cpwx-vrp4-4pq7) |
| Pair 2 · Potential typosquatting | The project's internal guide names a fictional package `helpdesk-time`. A proposed change references `helpdesktime` from a newly created publisher account with no link to the expected source. The names are similar. The proposed package's intent is unknown. | Identify evidence you need before installation, and decide how to handle the change while the package remains unverified. |
| Group of three · Compromised build input | A proposed third-party build helper uses a mutable branch reference. Its workflow would have repository write permission. Tests passed in a previous run against a revision the team did not record. | Assess the impact of a changed action revision, and specify provenance, permission and release controls. |

## Risk worksheet

| Case | Asset and impact | What ordinary tests could establish | Evidence and preventative controls | Release decision and justification |
|---|---|---|---|---|
| Package vulnerability | | | | |
| Lookalike package | | | | |
| Build helper | | | | |

**Compare.** Which case involves a known weakness in a version, which involves uncertain publisher intent, and which involves a mutable build dependency?
