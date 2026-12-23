# Suggestions

## 2026-09-30: keep repository metadata consistent

- Opportunity: a package declaration alone can leave the repository license undiscoverable.
- Proposal: include a root-license existence check in the packaging checks and compare it with declared terms when available.
- Estimated impact: low maintenance effort; prevents recurrence of the missing [LICENSE](LICENSE). Reference: [QUICK_FACTS.md](QUICK_FACTS.md).

## 2026-10-25: Keep the dependency decision current

- Problem: a future advisory or Python-support change can invalidate a currently reviewed pin.
- Proposal: keep the reviewed combo-lock build aligned with the hub image. When the image changes, rerun the [installed-metadata and lock behavior tests](test/test_dependency_security.py), archive checks and normal CI.
- Estimated impact: a small recurring review; no runtime feature change or release is implied.

## 2026-12-23: Show the mode on a screen for as long as it lasts

- Problem: only the start of party mode is drawn; nothing says when it ends by itself.
- Proposal: send the end time with the scene, so that a screen can show a small sign until then.
- Estimated impact: one field; no change to what is said.
