# Exercise 4 · Build a security CI workflow

**45 minutes · Guided configuration with an independent red/green check**

Use your [Block 2 repository](../README.md) and the [CI evidence log](../materials/worksheets/exercise-4-ci-evidence-log.md). The app and tests run independently of Exercise 3. The workflow audits the full runtime manifest, `requirements.txt`.

## 1. Read the workflow · 10 minutes

Open `.github/workflows/security.yml` in the editor. Use `ls -a` if you are looking from a terminal. A **workflow** is a GitHub Actions configuration. An **event** starts it. A **job** is a set of steps run on a runner (a machine prepared for the job). A step that uses `uses` runs an action supplied by a repository. A step with `run` runs a shell command.

```mermaid
flowchart TD
    E["Push or pull request"] --> T["Behaviour tests"]
    E --> S["Static analysis"]
    E --> A["Dependency audit"]
    T --> R["Check results on the revision"]
    S --> R
    A --> R
```

In words, the event starts three independent jobs. Each new runner checks out the revision, sets up Python, installs the pins and runs its own check. The Codespace is your persistent editing environment. CI starts from the committed files on a fresh runner, without your editor state or local SQLite file.

Read the root keys `name`, `'on'`, `permissions` and `jobs`. Under each job follow the indentation from the job ID to `steps:` and its list entries. The workflow quotes `'on'` so older YAML parsers treat it as text. Use spaces consistently at each indentation level.

## 2. Understand the scaffold · 10 minutes

The workflow has `push` and `pull_request` triggers. Each job runs on `ubuntu-24.04` and uses these prepared steps.

| Step | Purpose |
|---|---|
| Check out this revision | Retrieve the commit whose results you will report. Full action SHA pins identify the selected supplier revision. `persist-credentials: false` avoids retaining the checkout token for later Git commands. |
| Set up Python | Select exact Python 3.14.10. |
| Install pinned runtime and teaching tools | Install wheels for both fixed sets. The shell command is quoted as YAML because `:all:` contains punctuation significant to YAML. |
| Check step at the end of each job | The scaffold exits with code 2 on purpose. This makes an incomplete workflow visible. |

In your private Classroom50 repo, run `git status --short` and confirm you recognise any existing changes. Then create a working branch.

```bash
git switch -c week11-ci
```

If that branch already exists, switch to it with `git switch week11-ci`. If you are working from an extracted ZIP without a GitHub repo, complete the files and use the local verification path in step 4.

## 3. Add three checks · 10 minutes

For **Behaviour tests**, replace the final `run: exit 2` line with the worked example. Keep the indentation aligned with the corresponding step's `name`.

```yaml
      - name: Verify behaviour
        run: python -m pytest -v
```

For **Static analysis**, use the application paths `app.py database.py validation.py`. For **Dependency audit**, adapt your Exercise 3 command to `requirements.txt`. The exact local commands are below. Transfer each matching command to the correct final `run:` line.

```bash
bandit app.py database.py validation.py
pip-audit --no-deps --disable-pip --progress-spinner off -r requirements.txt
```

The audit covers the pinned application packages and their transitive dependencies. The tooling environment and container OS have separate supply chains. Every command returns an exit status. A zero means the check completed successfully under its rules. A non-zero marks failure. The jobs omit dependencies on one another, so a red test job leaves the other jobs able to report.

Check basic YAML parsing locally from the activated environment.

```bash
python -c 'from pathlib import Path; import yaml; w=yaml.safe_load(Path(".github/workflows/security.yml").read_text()); print(w["on"], list(w["jobs"]))'
```

Expect `['push', 'pull_request'] ['tests', 'static', 'audit']`. This catches syntax errors and confirms these keys. Hosted Actions is still the authority for workflow validation and execution.

```bash
git add .github/workflows/security.yml
git diff --cached
git commit -m "Run three independent security checks"
git push -u origin week11-ci
```

In GitHub, go to **Actions → Security CI → run for your branch and commit**. Click each job, then its last step to read the command and exit status. A commit records a revision, a push sends it to GitHub, and a pull request proposes merging a branch. A PR can optionally be opened after restoring the test rule, if your tutor asks. Check the revision and event in the log before taking evidence.

## 4. Observe red and green · 10 minutes

On the private exercise branch, make a temporary **boundary regression** in `validation.py`. In `validate_title` change `<= MAX_TITLE_LENGTH` to `< MAX_TITLE_LENGTH`. This rejects 60 characters that the contract allows. Keep the contract tests as written. Locally run `python -m pytest -v` and find the two boundary failures in the output.

With hosted CI available, commit just that change, push and inspect the failed test job. Check that the other jobs still ran. Restore the inclusive comparison, rerun locally, commit and push again. Record the new commit and the test job result. You can use these commands for each commit after making the relevant edit.

```bash
git add validation.py
git diff --cached
git commit -m "Demonstrate title boundary regression"
git push
```

For the restored comparison, use the commit message `Restore inclusive title boundary`. Expect the restored app's tests to return 0. Record any genuine advisory or service error separately.

If Actions is disabled or queued, run the three commands from the completed workflow against the temporary regression and then against the repaired code. Capture `printf 'Exit: %s\n' "$?"` immediately after each check and continue to the other commands. Compare with the [local CI-equivalent evidence](../materials/evidence/ci-red-green.txt). Record the hosted run as pending or unverified. If the advisory service is unavailable, use the dated audit as previous evidence.

## 5. Secure the workflow · 5 minutes

In your own words, identify one risk each addressed by read-only `contents` permission, trusted full action SHA pins, keeping secrets out of these checks and pinning dependencies. Where would you verify whether a failed check blocks a merge? A ruleset or branch protection with required check contexts applies that enforcement. Distinguish a green pipeline from approval to release.

**Core hand-in** includes the completed workflow, a red/green status record and a brief permissions and scope explanation in the [CI evidence log](../materials/worksheets/exercise-4-ci-evidence-log.md). **Extensions** include mapping required checks for a protected branch with tutor permission, verifying action release provenance, or proposing separate dependency audit coverage for the development environment.

| Symptom | Check |
|---|---|
| Workflow syntax error or no jobs | Look at indentation and the `jobs` key. Keep both the action's version string and the installer command quoted as shown. |
| Exit 2 in a job | Check whether its placeholder is still present. |
| Status appears on a different revision | Compare the run's commit and event to the commit you pushed. |
| Build queued or Actions disabled | Use the local path and record the missing hosted evidence. |
| Audit reports a finding or outage | Investigate the log and keep the check result in the evidence record. |

**Check your reasoning.** What would change if the audit job used `needs: tests`? How could that affect risk decisions when tests fail?
