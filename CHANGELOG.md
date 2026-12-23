# Changelog

## 0.1.15a1 (2026-12-23)

- Turning party mode on sends `meta.scene` `{"kind": "party"}` (`PARTY_SCENE`) with its reply, so that a screen can show a short burst of colour. The words are unchanged, and a client that draws no scenes ignores the key. The contract is in the Thalovant terminal's `docs/scenes.md`.
- Pre-release version: not published yet.

- Require Python 3.11 or newer and `filelock>=4.5.1,<5`. If you use Python 3.10, create a new virtual environment with Python 3.11 or later before upgrading.
- Packaging moved from `setup.py` to `pyproject.toml`. The installed files, requirements and entry point are the same.
- The release workflow is back to the inline one of 0.1.13. Tag v0.1.14 tried the shared skill-index workflow, which a public repository cannot call (thalovant/skill-index is private), so no run started and 0.1.14 was published nowhere. Publishing to the skill index still needs a valid `THALOVANT_RELEASE_TOKEN` (0.1.13 got 401 "Invalid access token"); PyPI and the GitHub release do not.

## 0.1.13 (2026-12-01)

- **Requirement raised:** thalovant-skillkit >= 0.29.2 (0.1.12, the last published release, asked for >= 0.28.0). This release needs a runtime with thalovant-skillkit >= 0.29.2. Runtime images v1.26.4 and v1.29.0 ship a newer kit (0.40.0 and 0.41.1). A v1.23.0 runtime ships only 0.2.0: there the install fetches the kit from the package index when its environment holds one older than 0.29.2, which replaces the kit every skill on that runtime shares.
- No other change: the code is 0.1.12's.

## 0.1.12 (2026-11-10)

- `SPEECH_STYLE` (skillkit 0.34) is declared, so a reply a translator writes as two sentences, or with a colon or a dash, is paced from its own words. Every reply the skill ships today is one short sentence, so nothing sounds different yet. The import is guarded: a hub keeps the skillkit it loaded until its runtime restarts, and on a kit older than 0.34 the skill loads and speaks plainly. The kit floor is unchanged.

## 0.1.11 (2026-10-12)

- Mode commands route by intent in the 11 languages the hubs serve. German
  wrote "Party-Modus", which padatious reads as one word that "Partymodus"
  never matches; the French lines had no accents ("mode fete"), and padatious
  keeps them, so "active le mode fête" went to the fallback. Both spellings
  are lines now, with the everyday forms: "party mode on/off", "mets le mode
  fête", "schalte den Partymodus ein", "is party mode active".
- Rewrote the Italian, Catalan, Galician, Basque and Hindi lines, which were
  machine translations ("modalità partito", "mode de partit", "Partidaren
  modua" -- a political party; "प्रस्थान पार्टी मोड"). Every line stays a
  literal sentence, so the fallback still matches each one.

## 0.1.10 (2026-10-10)

- Requires thalovant-skillkit 0.25.0. Earlier kits dropped the marks that
  spell a letter when folding text: the Hindi vowel signs and virama, the Thai
  tone marks and the Japanese voicing marks. This skill matches its own intent
  lines with the kit's folding, and 31 hi-IN, 27 th-TH and 12 ja-JP of them
  now keep those marks. A hub only takes the new kit when a skill it runs
  requires it.

## 0.1.9 (2026-10-04)

- Use SkillKit 0.24.2's cached command matching and explicit speaker/language replies.
- Require complete commands for mode changes; preserve contextual status questions.
- Reject anonymous framework identities instead of sharing a mode accidentally.
- Repair contradictory enable/disable translations and political-party mistranslations;
  regenerate common regional resources from the corrected sources.
- Exercise every packaged command and all 65 locales through native OVOS turns.
- Declare Python 3.10+ and license metadata; verify source archives and wheels.
- Build once for independent PyPI, GitHub, and marketplace publication.

## 0.1.8 (2026-09-26)

- Spell the French party-mode lines with their accents: "Le mode fête est
  activé", "désactivé", "Mode fête activé". Without them espeak-ng, which
  phonemises for the Thalovant voice, said "fəte" and "dəzaktiv". The
  regional French locales are regenerated from fr-FR.
- Requires thalovant-skillkit 0.22.0, which sends `utterance_ssml` and checks
  speech markup. Nothing here needs markup: every reply is one short status
  line, spoken through the kit's `speak`.

## 0.1.7 (2026-09-19)

- Complete 19 common regional resource sets using shared translations and explicit
  regional wording; keep existing regional translations.
- Use SkillKit 0.15 regional generation and freshness checks, with complete files
  for native OVOS and direct resource readers.
- Update resource and regional behavior tests and document translation provenance.


## 0.1.6 - 2026-09-19

- Use SkillKit 0.14 regional fallback for compatible language variants without duplicating translations. Preserve the requesting session language.
- Exercise regional requests through the native OVOS test harness.

## 0.1.5 - 2026-09-13

- Use a synchronized SkillKit state store with monotonic expiry and a 1,024-scope capacity.
- Handle malformed TTL settings and replace unrelated Danish/Basque/Thai commands with explicit mode requests.
- Include requirements.txt in the source distribution and verify native OVOS fallback routing.
- Run complete unit/native OVOS suites on Python 3.10, 3.12 and 3.14; verify built wheel and source-distribution resources in CI.
