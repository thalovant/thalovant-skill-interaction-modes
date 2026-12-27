# Maintenance report

## 2026-12-27: the release reaches the marketplace without a stored token

- **Limits:** no release has gone through it yet; the next version tag is the first.
- **Why:** the `marketplace` job needed `THALOVANT_RELEASE_TOKEN`, which can publish every platform skill and should not sit in a public repository's settings.
- **What:** [release.yml](.github/workflows/release.yml) calls `publish-skill.yml` in `thalovant/.github`, which signs in with the run's own GitHub identity. The API takes a wheel only from the repository registered for the skill, on the tag of the wheel's version. A run started by hand has to start from the tag itself. The build, PyPI and GitHub release jobs do the same as before.
- **Tests:** `test_a_release_stores_no_token_and_only_its_two_uploads_can_prove_who_they_are` in [test_contract.py](test/test_contract.py); the shared workflow has its own.
- **Transparency Report:** AI model Claude Opus 5.6 in Claude Code wrote the workflow, the test and this entry, asked for by the owner. No human line-by-line review.

## 2026-12-25: checks run from the shared skill CI

- **Why:** this repository's test, intent and package workflows were copies of what every skill runs, and every merge ran again on `main` the checks its pull request had just passed on the same files.
- **What:** `.github/workflows/ci.yml` calls `skill-ci.yml` in `thalovant/.github` with the same Python versions, install and test commands. `test.yml`, `intents.yml`, `artifacts.yml`, `runtime.yml` and `.github/scripts/ci_scope.py` are removed. `release.yml` is unchanged.
- **Pin (same day):** `ci.yml` names the shared workflow by full commit, with the comment `# main`, as the supply-chain check requires. A change to the shared file reaches this skill only when that line moves.
- **Verification:** the pull request's own run: lint, the intent and package checks, and the suite on each Python version.
- **Not covered:** no release was cut. The release workflow installs and tests on its own, as before.
- **Transparency Report:** AI model Claude Fable 5.2 (`claude-fable-5-2`) in Claude Code. No human line-by-line review.

## 2026-09-30: license and language metadata

Added a root Apache-2.0 license, documented GitHub's detected languages (Python), and updated repository reference, audit, and navigation files. License basis: Existing `setup.py` declaration.

Verification: `python -m pytest test -q --maxfail=1 --disable-warnings` — ModuleNotFoundError: No module named 'thalovant_skillkit'; collection blocked in the local environment.

### Transparency Report

- AI Model: GPT-6 (Codex).
- Actions Taken: inspected GitHub metadata, package declarations, source symbols and tests; added license text and documentation; checked the final diff.
- Oversight: the user requested the update and explicitly selected proprietary terms for repositories with no existing declaration. The assistant performed automated validation; no human line-by-line review is claimed.

Metadata validation: 116 checks passed across the 29 repositories (canonical license text, new documentation links and headers, source citations, and metadata-only change scope).

## 2026-10-25: Filelock compatibility pin

Pinned the actual package dependency and requirements install route to `filelock==3.20.3`; added three focused regression tests and updated maintenance navigation. No skill runtime behavior, permissions, catalog, package version or release workflow was changed.

Local Python 3.12.12 verification: tests: 365 passed in 6.77s. All three [dependency tests](test/test_dependency_security.py) pass. The sdist-to-wheel build and `thalovant-skillkit check-artifacts` pass; wheel `Requires-Dist` contains exactly `filelock==3.20.3`. The combined isolated skill environment passes `uv pip check`. Hosted CI remains a merge gate; other interpreter versions were not rerun locally.

### Transparency Report

Codex (exact runtime model identifier unavailable) inspected the install paths and primary advisories, added the pin/tests and ran local checks. The user authorized dependency remediation. Human review and hosted checks precede any merge; no skill release or deployment was performed.

## 2026-11-03: filelock split by Python version

Replaced the single `filelock==3.20.3` requirement with two lines split by marker: 3.20.3 on Python 3.10 and `>=4.2.1,<5` on 3.11+. Added the reviewed combo-lock build to both install routes: `[tool.uv] override-dependencies` in [pyproject.toml](pyproject.toml), and [.github/ci/runtime-security-requirements.txt](.github/ci/runtime-security-requirements.txt) for the pip install in [.github/scripts/check_installed.py](.github/scripts/check_installed.py). Rewrote [test_dependency_security.py](test/test_dependency_security.py) to guard the split. Reason and residual risk: [AUDIT.md](AUDIT.md). Skill behavior, version, catalog and release workflow are unchanged.

Verification (local): Python 3.10 suite 366 passed, 1 skipped; Python 3.14 suite 367 passed; installed-wheel check on 3.12 passed; a hub-style install of the wheel under the runtime's filelock constraint succeeded.

### Transparency Report

- AI Model: Claude Opus 5.5 (Claude Code).
- Actions Taken: checked the advisory ranges and filelock's Python support, reproduced the hub-install conflict, changed the requirement, the uv configuration, the CI requirements file and the installed-wheel script, rewrote the dependency guard tests, ran the suites on 3.10, 3.12 and 3.14, and updated the docs.
- Oversight: the change is reviewed through a pull request with hosted CI. No release, catalog change or deployment is part of it.

## 2026-11-03: filelock split follow-up

Added `-r .github/ci/runtime-security-requirements.txt` to the uv installs in the test and release workflows, so they check the combo-lock archive hash, which uv does not check on an override. The release step adds it only when the checked-out tag has the file, so older tags stay re-releasable. Corrected the [pyproject.toml](pyproject.toml) comment and [AUDIT.md](AUDIT.md) to match, capped the 3.10 override at `combo-lock>=0.3,<0.4`, and made the dependency guard tests compare the override list and the CI requirements file entry by entry. The new assertions were mutation-checked. Verification: Python 3.10 366 passed, 1 skipped; Python 3.14 367 passed.

### Transparency Report

- AI Model: Claude Opus 5.5 (Claude Code); the findings came from an independent Claude review agent.
- Actions Taken: verified that uv ignores the fragment on overrides and checks it on `-r` requirements, changed two workflow install lines, the override range and the guard test, ran the suites on 3.10 and 3.14, and updated the docs.
- Oversight: pull request with hosted CI; no release or deployment.

## 2026-11-10: 0.1.12, speech pacing and markup

- `SPEECH_STYLE` (skillkit 0.34) is declared, so a reply a translator writes as two sentences, or with a colon or a dash, is paced from its own words. Every reply the skill ships today is one short sentence, so nothing sounds different yet. The import is guarded: a hub keeps the skillkit it loaded until its runtime restarts, and on a kit older than 0.34 the skill loads and speaks plainly. The kit floor is unchanged.

Verification: full suite on skillkit 0.35.0: 370 passed; on skillkit 0.29.2: 368 passed, 2 skipped.

### Transparency Report

- AI Model: Claude Sonnet 5.5 (Claude Code).
- Actions Taken: declared the skill's `SPEECH_STYLE` behind a guarded import, adapted the reply code and tests, and ran the suite on the current skillkit and on skillkit 0.29.2.
- Oversight: automated test runs and CI; the maintainer reviews the pull request before release.

## 2026-12-07: packaging in pyproject.toml

`setup.py` is gone; its fields are in `[project]`, with the version still read from `version.py` and the dependencies still from `requirements.txt`. The wheel and sdist built before and after were compared: the same files (the sdist no longer holds `setup.py`), the same requirements and entry point. Metadata differences are listed in the pull request.

### Transparency Report

- AI Model: Claude Sonnet 5.5 (Claude Code).
- Actions Taken: converted the packaging and compared the built distributions; no release, tag or deployment.

## 2026-12-23: scenes for a screen (0.1.15a1)

Turning party mode on sends `meta.scene` `{"kind": "party"}` (`PARTY_SCENE`) with its reply, so that a screen can show a short burst of colour. The words are unchanged, and a client that draws no scenes ignores the key. The contract is in the Thalovant terminal's `docs/scenes.md`.

Verification: `pytest`, Python 3.13, skillkit 0.44.0: 371 passed.

### Transparency Report

- AI Model: Claude Opus 5.6 (Claude Code).
- Actions Taken: wrote the scene code, its tests and these notes.
- Oversight: automated tests and CI; the owner reviews the pull request and decides the release.
