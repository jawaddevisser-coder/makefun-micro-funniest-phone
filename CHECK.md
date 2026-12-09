# CHECK — funniest-phone (local test results)

Date: 2026-12-09 ~11:05 WIB (revisor retry, batch 9 Des)
Tester: revisor subagent (persetujuan Jawwad 9 Des 2026 10:58 WIB)

## Entry line

> I have 4,000 photos of your dog and not one of me. I am the camera, not the family.

- Length: 83 characters (no trailing newline) — inside the 1–200 gate.
- Output file: 83 bytes.

## Local test (grader-style)

Setup: `main.py` copied to a read-only dir (`/tmp/fp-test/ro`, mode 555,
file mode 444), run as user `nobody` from cwd `/`, twice, to the same
output dir via `MAKEFUN_OUTPUT_DIR=/tmp/fp-test/out`.

- Run 1: exit 0
- Run 2: exit 0
- sha256 run 1: `28e5f909cc8a8857059289560b8fbf333212d6fd9d1947062b79addb6736375a`
- sha256 run 2: `28e5f909cc8a8857059289560b8fbf333212d6fd9d1947062b79addb6736375a`
- `cmp` run 1 vs run 2: IDENTICAL (byte-identical)
- `od -c` confirms the file is exactly the line, no trailing newline.

Fallback check: when `MAKEFUN_OUTPUT_DIR` points at a dir `nobody` cannot
write, the program falls through to `/output/entry.txt` (exit 0, same
content, owned by `nobody`). `/output` itself is never modified or deleted
by the program.

## Verdict

PASS — deterministic, stdlib-only (`os`, `sys`), exits 0 twice as `nobody`
from `/`, byte-identical output. No fix needed.
