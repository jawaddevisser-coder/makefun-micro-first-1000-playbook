# CHECK.md — local test results

Date: 2026-12-09 (WIB). Entry: The First $1,000 Playbook
(`u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`).

## Gate check (local)

- `entry.txt` produced by `main.py`: 822 characters, 822 bytes, UTF-8,
  non-whitespace — inside the gate's 1–900 characters.
- sha256 of the produced text:
  `270753b143bfbdd5a0024bcba67bd5d6f16caa90faddd13f02ffea859688cbd8`

## Determinism test (read-only copy, user `nobody`, cwd=`/`)

- Copied the entry to a read-only directory (`chmod -R a-w`, readable by
  `nobody`), ran as `nobody` from `/` with
  `MAKEFUN_OUTPUT_DIR=/tmp/f1000-test/out`:
  - Run 1: exit 0, `wrote 822 chars`, sha256 `270753b1…`
  - Run 2: exit 0, `wrote 822 chars`, sha256 `270753b1…`
  - Result: both runs exit 0 and are byte-identical.

## Offline test

- Same read-only copy, run inside `unshare -n` (no network namespace)
  as `nobody`: exit 0, sha256 `270753b1…` — identical to the online runs.
- `main.py` imports only `os` (stdlib); no `socket`/`urllib`/`requests`/
  `http` references.

## Files

- `main.py` — stdlib only; tries `$MAKEFUN_OUTPUT_DIR/entry.txt`, then
  `/output/entry.txt`, then `entry.txt` beside the script; never deletes,
  renames or chmods `/output` itself; verifies the written bytes by
  reading them back.
- `.makefun/freshness.json` — 287 bytes, drand quicknet round 34660099
  (2026-12-09T02:34:21Z, after the competition opened 01:00Z).
- `.makefun/owner.json` — wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`.
- `README.md` — 3 live make.fun badges at the top.
