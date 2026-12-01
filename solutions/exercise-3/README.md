# Exercise 3 · Worked dependency pin update

[requirements-audit.txt](requirements-audit.txt) shows the one-line pin change to Jinja2 3.1.6. It matches the patch release identified in the [advisory extract](../../materials/evidence/jinja-advisory.md). The app already uses that release through its runtime manifest.

Use the file as an advisory lookup input. From the repository root with the virtual environment active, run the following command to audit the exemplar directly.

```bash
pip-audit --no-deps --disable-pip --progress-spinner off -r solutions/exercise-3/requirements-audit.txt
```

Compare the result with the [captured before and after results](../../materials/evidence/dependency-audit.txt). The service may report new advisories over time. Follow the [exercise](../../exercises/exercise-3-dependency-audit.md) to check the runtime installation and its tests.
