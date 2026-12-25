# Evidence — Mark of Blood

Recorded 2026-12-25. Toolchain: blood 0.0.23.

- `blood check` — pass.
- `blood lint` — 0 findings.
- `blood test` — 3 of 3 pass. The tests carry the FNV-1a 64 known vectors: fnv of the empty string is 14695981039346656037, fnv of "a" is 12638187200555641996, fnv of "hello\n" is 12230792304413059251.
- Binary: `mark_of_blood`, about 174 KB, native ELF.
- Independent implementation: `mark.py verify` recomputes the digest in Python. The Python result agrees with the spell on stamp and check.
- Negative paths: a tampered document returns `digest_ok=false` with exit 1. An unmarked document returns UNMARKED with exit 2.
- Real use: the spell stamped Diariu5 issue 75 on 2026-12-25. The check passed. A one-word edit to the title failed the check, in both implementations.
- Independent review: pending. The spell stands at Cast, not Verified.
