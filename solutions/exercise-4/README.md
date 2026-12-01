# Exercise 4 · Worked security CI workflow

[security.yml](security.yml) is a complete GitHub Actions workflow. It runs pytest, Bandit and the dependency audit in independent jobs. Each job installs the pinned packages and runs one check. Check failures propagate through the commands' exit statuses.

To try the exemplar in a clean copy, replace `.github/workflows/security.yml` with this file. Open the [exercise walkthrough](../../exercises/exercise-4-security-ci.md) to run the checks locally or push the completed file on your private exercise branch and inspect the hosted results. The [captured local runs](../../materials/evidence/ci-red-green.txt) show the expected difference between the temporary boundary regression and the restored validation rule.
