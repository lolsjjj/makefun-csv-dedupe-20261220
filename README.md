# CSV Dedupe Sprint — single-pass Set, first occurrence kept

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/lolsjjj/makefun-csv-dedupe-20261220/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/lolsjjj/makefun-csv-dedupe-20261220/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

`entry.txt` is the judged Node program (`main.mjs`, under 1000 characters);
`main.py` is the repository entrypoint that writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Algorithm

The program processes every `/input/<id>.in` file to `/output/<id>.out`:

1. Read the whole file once and split it on `\n`.
2. Drop the split artifact of a final newline, then ignore a single
   trailing empty line if one remains.
3. Emit the first line (the header) once, unchanged, without seeding the
   dedupe set with it — so a data row equal to the header is kept on its
   first occurrence as data and removed thereafter.
4. For each data row, strip a trailing `\r` (CRLF input is normalised to
   LF output, so the same row with either line ending dedupes), then do
   one `Set` insertion: if the set grew, this is the row's first
   occurrence and it is appended to the output in original order.
   Rows are compared as whole lines, so quoted commas, spacing, and case
   are all significant, exactly as specified.
5. Join the kept rows once and write them in a single buffered write,
   every line newline-terminated. An empty input produces an empty output.

## Complexity

One pass over the rows with average O(1) set lookups: O(n) time in the
input size and O(u) extra memory for the `u` unique rows held in the set
(plus the input/output buffers). No dependencies, no per-row I/O, no
re-scanning.
