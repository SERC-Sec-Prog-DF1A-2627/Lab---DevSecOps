# Exercise 3 · Dependency vulnerability scanning

**25 minutes · Guided audit and semi-independent advisory decision**

Work in the [Block 2 repository](../README.md). Start with the corrected app and its passing tests. Activate `.venv` in the terminal. Use the [advisory record](../materials/worksheets/exercise-3-advisory-record.md) during the exercise.

## 1. Understand · 5 minutes

`pip` installs Python packages, commonly from the PyPI registry. A version constraint describes which releases are permitted. `==` selects one specific version. An app dependency is **direct** if we choose it explicitly, and **transitive** if one of our dependencies requires it.

Open `requirements.txt`. Flask and Flask-WTF are direct requirements. Flask relies on Jinja2 for templates and Werkzeug for HTTP support. The Linux runtime manifest pins those and the other resolved app packages. Development tools have separate pins in `requirements-dev.txt`.

Open `requirements-audit.txt`. This is a one-package historical lookup input for Exercise 3. Its initial pin is `jinja2==3.1.5`. All app setup commands use `requirements.txt` and `requirements-dev.txt`. Keep the historical file out of installations.

## 2. Scan · 5 minutes

```bash
pip-audit --version
pip-audit --no-deps --disable-pip --progress-spinner off -r requirements-audit.txt
printf 'Audit exit code: %s\n' "$?"
```

`-r` supplies the manifest. `--no-deps` limits the lookup to its explicitly pinned entries and `--disable-pip` prevents dependency resolution by pip for this lookup. The service still needs network access to return advisory data. `--progress-spinner off` makes console evidence easier to read. Pinning versions supports repeatability, and hashes can also verify the downloaded bytes.

Read the package, version, advisory ID and fix versions. The captured PyPI-service result found `PYSEC-2026-1471` and listed 3.1.6 as a fix. It printed two rows with the **same** ID, so count distinct advisories by identifier. Later service data may display one row or different aliases. A report with a finding returns exit 1. For external service failure, use the [dated captured audit](../materials/evidence/dependency-audit.txt) and [advisory extract](../materials/evidence/jinja-advisory.md). Give the evidence status in your record.

## 3. Investigate and remediate · 10 minutes

Start with the [advisory extract](../materials/evidence/jinja-advisory.md). Identify which version range is affected, what sort of application behaviour creates exposure and what the patched version changes at a high level. Then answer these questions in your own words.

- In this app, are templates supplied by developers or taken from a user's ticket? Find the template name in a `render_template(...)` call and the data passed to that template.
- Does reduced current exposure justify deferring an available compatible fix? What would you do if another app supports user-authored templates?
- What would show a compatibility problem after upgrading Jinja?

Edit only the one version pin in `requirements-audit.txt`, choosing the fixed version supported by the advisory. Retest the lookup and confirm the running app already uses its own fixed runtime set.

```bash
pip-audit --no-deps --disable-pip --progress-spinner off -r requirements-audit.txt
printf 'Audit exit code: %s\n' "$?"
python -m pip show Jinja2
python -m pip check
python -m pytest -v
```

In the captured run the updated historical lookup had no known vulnerabilities and returned 0. The app reports Jinja2 3.1.6 and has 25 passing tests. Updating the historical file demonstrates the advisory decision. The tests run with the pinned runtime installation and give limited compatibility evidence for Flask, routing and template behaviour.

## 4. Evidence · 5 minutes

Submit the before/after version and advisory ID, your exposure and compatibility judgement, the manifest edit, and audit and test evidence. Label any fallback excerpt with its date and source. Give one limit of SCA, for example whether it can evaluate a lookalike package or an unknown weakness. Use the [advisory record](../materials/worksheets/exercise-3-advisory-record.md) for your evidence.

**Extensions.** Trace a second transitive dependency with `python -m pip show Flask`, generate an SBOM using the CycloneDX option in `pip-audit --help` when available, investigate Dependabot's advisory notifications, or compare version pins with hashes.

| Symptom | Check |
|---|---|
| No findings on the first run | Verify you audited the historical file with the original version. Compare the captured data and the advisory ID. |
| Error contacting the service | Record the audit as unavailable and use the dated capture. |
| A new advisory appears after the change | Investigate it and preserve the finding. Report it as a new result with source and date. |
| App shows a different Jinja2 version | Check your active Python and reinstall from the normal pinned requirements files. |

**Check your reasoning.** How can the advisory be a correct match while the application has relatively low exposure to the affected feature?
