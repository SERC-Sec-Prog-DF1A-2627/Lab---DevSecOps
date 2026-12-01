# Jinja2 advisory extract

**Primary record checked 1 December 2026.** This paragraph and table summarise the maintainer advisory for offline reading. The [captured console output](dependency-audit.txt) comes from pip-audit's default PyPI advisory service.

| Field | Verified information |
|---|---|
| Package | Jinja2, Python package registry |
| Identifier and aliases | GHSA-cpwx-vrp4-4pq7, CVE-2025-27516 and PYSEC-2026-1471 |
| Disclosure | 5 March 2025 |
| Affected | Through 3.1.5 inclusive |
| First patched version | 3.1.6 |
| Impact | An application that executes attacker-controlled templates in the Jinja sandbox can face a sandbox escape. The fix ensures the sandbox's attribute checks apply on the affected path. |
| Context here | Support Desk serves trusted, version-controlled templates. Ticket descriptions are passed in as data. A software inventory finding and the app's feature exposure are separate observations. |

The captured service produced two identical rows for one identifier. During your own run, check the source record, timestamp and aliases before counting distinct issues.

[Maintainer advisory](https://github.com/pallets/jinja/security/advisories/GHSA-cpwx-vrp4-4pq7) · [GitHub Advisory Database](https://github.com/advisories/GHSA-cpwx-vrp4-4pq7) · [OSV record](https://osv.dev/vulnerability/GHSA-cpwx-vrp4-4pq7)
