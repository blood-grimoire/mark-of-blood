#!/usr/bin/env python3
"""Mark of Blood — Python caller for the Blood stamper.

The Blood binary does the marking; it is Stdio-only (its source declares no
Fs/Env/Net), so this wrapper owns all file access and pipes content through.

Usage:
  mark.py stamp <handler> <in-file> <out-file>
  mark.py check <file>            -> prints the Blood verdict; exit mirrors it
  mark.py verify <file>           -> independent Python FNV-1a cross-check

The mark is a provenance checksum (FNV-1a 64), NOT a cryptographic signature.
"""
import subprocess
import sys
from pathlib import Path

BIN = Path(__file__).with_name("mark_of_blood")
MARK_PREFIX = "<!-- mark-of-blood v1 "


def run_blood(payload: bytes) -> tuple[int, str]:
    p = subprocess.run([str(BIN)], input=payload, capture_output=True)
    return p.returncode, p.stdout.decode()


def fnv1a64(data: bytes) -> int:
    h = 14695981039346656037
    for b in data:
        h = ((h ^ b) * 1099511628211) % (1 << 64)
    return h


def canonical(text: str) -> str:
    lines = text.splitlines()
    return "\n".join(lines) + ("\n" if lines else "")


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[1] == "stamp" and len(argv) == 5:
        handler, src, dst = argv[2], Path(argv[3]), Path(argv[4])
        body = src.read_text()
        rc, out = run_blood(f"stamp: {handler}\n{body}".encode())
        if rc != 0:
            print(f"stamp failed rc={rc}: {out}", file=sys.stderr)
            return rc
        dst.write_text(out)
        print(f"marked by {handler}: {src} -> {dst}")
        return 0
    if len(argv) == 3 and argv[1] == "check":
        doc = Path(argv[2]).read_text()
        rc, out = run_blood(f"check\n{doc}".encode())
        print(out.strip())
        return rc
    if len(argv) == 3 and argv[1] == "verify":
        doc = Path(argv[2]).read_text()
        lines = doc.splitlines()
        mark = next((l for l in reversed(lines) if l.startswith(MARK_PREFIX)), None)
        if mark is None:
            print("UNMARKED (python cross-check)")
            return 2
        body_lines = lines[: lines.index(mark)] if mark in lines else lines
        # body is everything before the mark line, canonicalized
        idx = len(lines) - 1 - lines[::-1].index(mark)
        digest = fnv1a64(canonical("\n".join(lines[:idx])).encode())
        claimed = int(mark.split("fnv1a64=")[1].split(" ")[0])
        handler = mark.split("handler=")[1].split(" ")[0]
        ok = digest == claimed
        print(f"MARKED handler={handler} digest_ok={str(ok).lower()} (python cross-check)")
        return 0 if ok else 1
    print(__doc__)
    return 64


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
