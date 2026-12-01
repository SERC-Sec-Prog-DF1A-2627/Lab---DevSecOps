# Block 2 reference notes · DevSecOps and software supply chains

**Secure Support Desk · Level 6**

DevSecOps makes development, operations and security responsible for the application's security throughout its lifecycle. Shift-left means starting selected checks while a change is still easy to correct. Release approval, monitoring, upgrades and incident response continue after CI.

## The supply chain

A release depends on source repositories, contributors, direct and transitive packages, registries, build tools, Actions and the runner or build environment. An attacker or defect in one of these can affect a verified application. Direct dependencies are chosen by the project. Transitive dependencies are brought in through those choices.

```mermaid
flowchart TD
    S["Secure Support Desk"] --> F["Flask"]
    S --> W["Flask-WTF"]
    F --> J["Jinja2"]
    F --> K["Werkzeug"]
    W --> T["WTForms"]
```

The simplified tree lists direct dependencies Flask and Flask-WTF and selected packages they require. The runtime manifest records exact versions for all resolved app packages. Package provenance is a separate question. A version says which release you selected. A hash verifies file content against an expected digest. Neither alone tells you whether the publisher and source are trusted.

| Risk | What to inspect |
|---|---|
| Known flaw in a package | Affected and fixed ranges, deployed version, reachable features, exploitability and compatibility of the update. |
| Lookalike, potentially malicious package | Spelling, project owners, official package reference, provenance and why the dependency is needed. |
| Compromised CI input | Action identity and revision, token scope, trusted execution context and secret exposure. |

SCA matches package identities and versions against known advisory data. An **advisory** describes affected versions, impact and, when available, patched versions or mitigation. Service outage, incomplete manifest coverage or an unknown issue can leave a coverage gap. An SBOM inventories components and helps trace exposure. Dependabot can report known vulnerable dependencies and may propose eligible updates. Review any proposed change with tests and context.

## CI and release

```mermaid
flowchart TD
    C["Commit event"] --> U["pytest job"]
    C --> S["Bandit job"]
    C --> A["pip-audit job"]
    U --> D["Review check evidence"]
    S --> D
    A --> D
    D --> R["Approval and required checks"]
```

Each job uses fresh runner state, checks out the revision and sets up the pinned environment. Your Codespace retains uncommitted work, installed packages and local data. An **event** triggers a workflow, a **job** groups steps on a runner and a **step** runs an action or shell command. Jobs may depend on others. Independence here means each check can be reported even if another fails.

| Workflow measure | What it provides |
|---|---|
| `contents: read` | The job token has only the repository content access it needs for checkout. |
| Trusted action at a full commit SHA | A precise reviewed revision, avoiding movement of a branch or tag under the same name. |
| Complete runtime pins | Repeated installation of the same version set and an auditable manifest. |
| Independent jobs | One failure leaves the other checks able to run. |
| Required status checks and rules | A repository enforcement decision about which conditions are needed before a protected merge. |

Use severity as one input. Impact depends on use and exposure. Consider urgency, reachability, alternatives, scope of test coverage and whether the scan completed. A release decision states evidence, approver, residual risk and follow-up. A time-limited exception needs an owner, expiry or review and a reason.

## Independent route

Work through the three scenario cards, audit the historical manifest and complete the three CI checks. Use the captured evidence if a service is unavailable. Finish with six short decisions and a release policy. This block includes its own app and tests.
