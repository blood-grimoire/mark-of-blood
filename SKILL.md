# Mark of Blood — agent brief

You call this spell through the Python host `mark.py` or through the binary `mark_of_blood`. You never modify the spell.

## Call

```
python3 mark.py stamp <handler> <input-file> <output-file>
python3 mark.py check <file>
python3 mark.py verify <file>
```

The `verify` command checks the mark with the independent Python implementation. The command does not call the spell.

## Input

A text document. The stamp command adds one mark line at the end. The check command reads a marked document.

## Output

- stamp: the marked document in the output file.
- check: one verdict line. Exit 0 means the mark holds. Exit 1 means the digest fails. Exit 2 means the document carries no mark.

## Rules for the caller

- The mark is a provenance checksum. The mark is not a cryptographic signature. A determined editor can restamp a changed document. You state this limit when you present a marked document as evidence.
- A failed check is a result. You report the verdict as the spell states it.
