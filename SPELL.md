# Mark of Blood — the spell

**Status:** Cast

## Purpose

The spell stamps a document with a provenance mark. The mark names the handler and carries a checksum of the document body. A later check recomputes the checksum and reports the result. The spell proves that a document matches its mark. The spell does not prove who held the document.

## Protocol

The spell reads all input from standard input. The first line is the command.

- `stamp: <handler>` — the spell prints the document body and one mark line. The exit code is 0.
- `check` — the input is a marked document. The spell prints one verdict line. The exit code states the result.

## Formats

The mark line has this exact shape:

```
<!-- mark-of-blood v1 handler=<handler> fnv1a64=<decimal> -->
```

The checksum is FNV-1a 64 over the canonical body. The canonical body joins the document lines with `\n` and adds one trailing `\n`. FNV-1a 64 uses offset basis 14695981039346656037 and prime 1099511628211, with wrapping arithmetic.

The verdict line has one of these shapes:

- `MARKED handler=<h> digest_ok=true` — exit 0.
- `MARKED handler=<h> digest_ok=false` — exit 1.
- `UNMARKED` — exit 2.

## Limits

The declared operating limit is 1,048,576 input bytes and 1,000 ms of execution. The host enforces the limits. The spell holds the whole input in memory.

## Failure modes

- A changed body fails the digest. The verdict states `digest_ok=false`. The exit code is 1.
- A document with no mark returns UNMARKED. The exit code is 2.
- An empty handler fails the check. The verdict states `digest_ok=false`.
