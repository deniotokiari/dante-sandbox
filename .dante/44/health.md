# Health: dante-sandbox

CI runs tests only (no lint or build); tests pass locally. The one declared dependency, `requests==2.31.0`, is behind the newest release within its major (2.34.2). Vulnerabilities not checked: pip-audit not available.

## Checks

| area | command | exit | result |
|---|---|---|---|
| CI (ci.yml, job test) | `python3 -m unittest discover -s tests -t .` | 0 | passes: Ran 15 tests, OK |
| outdated | `python3 -m pip list --outdated --format=json` | 0 | environment-wide list (not project-scoped, no venv). The only declared dependency, requests, is listed: installed 2.32.5, latest 2.34.2 (minor, no major). The pin in requirements.txt is 2.31.0 |
| vulnerable | `python3 -m pip_audit -r requirements.txt` | - | not checked: pip-audit not available (`No module named pip_audit`) |

## Findings

- F-1 (low): `requests==2.31.0` is pinned below the newest release in its major (latest seen 2.34.2, a minor bump) · evidence: `cat requirements.txt`: `requests==2.31.0`; `pip list --outdated --format=json`: `"name": "requests", "version": "2.32.5", "latest_version": "2.34.2"` · suggested issue: "Bump requests to the newest 2.x release"
- F-2 (low): vulnerabilities in `requests==2.31.0` could not be checked · evidence: `python3 -m pip_audit -r requirements.txt`: `No module named pip_audit` · suggested issue: "Add a dependency vulnerability audit (pip-audit) to CI"
- F-3 (low): CI runs only the unit tests: no lint, no build, no dependency install step, no pinned Python version (`.python-version` absent, no setup-python); the runner's default Python is used · evidence: `.github/workflows/ci.yml`: the only step after checkout is `run: python3 -m unittest discover -s tests -t .` · suggested issue: "Pin the Python version in CI and add a lint check"
- F-4 (low): no lockfile; `requirements.txt` is the only pin and `pyproject.toml` declares no dependencies, so they can drift apart · evidence: `cat pyproject.toml`: `[project]` has name, version, description only · suggested issue: "Declare dependencies in pyproject.toml and add a lockfile"
- F-5 (low): `dante-setup` composite is a no-op placeholder, and Dependabot covers only the `github-actions` ecosystem (limited to `deniotokiari/dante-ai/*`), not pip · evidence: `.github/actions/dante-setup/action.yml`: `run: "true"`; `.github/dependabot.yml`: `package-ecosystem: github-actions` only · suggested issue: "Enable Dependabot for pip"

Pinning and permissions (observed, no finding): `ci.yml` pins `actions/checkout` to a full SHA (`# v7.0.1`), has `permissions: contents: read` and `persist-credentials: false`; no dependency caching (nothing is installed). `dante.yml` pins the reusable workflow to a full SHA.
