<p align="center"><img src="assets/logo.png" alt="Mark of Blood" width="280"></p>

# Mark of Blood — provenance stamper

First spell of the blood-grimoire house, written in the Blood language (0.0.23).
Built 2026-12-25 by Alfred, on Mike's word. Lab tool — Blood is early pre-alpha.

## What it does
Pipes a document through a Stdio-only Blood binary that appends a provenance mark:

```
<!-- mark-of-blood v1 handler=alfred fnv1a64=13257965289458582720 -->
```

Anyone can then check the document: the tool recomputes the mark over the body
and reports whether it still matches, and who the recorded handler is.

## Why Blood
The binary's `main` declares no Fs, Env, or Net service and provides only
`std.sys.Host` for Stdio at the root. The Blood compiler enforces that: code
that tried to read a file or the environment without declaring it was refused
at check time in the deep-dive experiments. The stamper therefore *cannot*
read your files, inspect your environment, or phone home — the caller
(`mark.py`) owns all file access and pipes content through stdin/stdout.

## Honest limits
The mark is an **FNV-1a 64 checksum, not a cryptographic signature.** It makes
casual edits, truncation, and wrong-handler claims visible (see the tamper
receipt below). It does not stop a determined re-stamper. Blood's own crypto
is pre-alpha and unaudited, so it is deliberately not used. A future v2 could
move the digest to an external, audited signer — the mark format carries a
`v1` for exactly that reason.

Canonical form: the digest covers the body as lines joined with `\n` plus one
trailing `\n`. Stamping normalizes the body to that form.

## Use
```sh
blood build            # produces ./mark_of_blood
python3 mark.py stamp <handler> <in-file> <out-file>
python3 mark.py check <file>     # Blood verdict; exit 0 ok / 1 digest mismatch / 2 unmarked
python3 mark.py verify <file>    # independent Python FNV-1a cross-check, same exits
```
Raw protocol (stdin): first line `stamp: <handler>` or `check`, then the document.

## Receipts (2026-12-25, this VM, Blood 0.0.23)
- `blood check` ok · `blood lint` 0 findings · `blood test` 3/3 passed
  (FNV known vectors, mark-line format, field extraction)
- Binary: 174K stripped ELF
- Stamp → check: `MARKED handler=alfred digest_ok=true` (rc 0); Python
  cross-check agreed on the same digest.
- Tamper (one phrase inserted in the body) → Blood and Python both:
  `digest_ok=false` (rc 1)
- Unmarked document → `UNMARKED` (rc 2)
