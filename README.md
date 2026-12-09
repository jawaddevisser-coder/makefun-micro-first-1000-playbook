[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) [![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/jawaddevisser-coder/makefun-micro-first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) [![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/jawaddevisser-coder/makefun-micro-first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

A program that writes one short, concrete plan for making $1,000 in the
first week with an AI agent — 780 characters, no hype, every number shown.

Bounty: [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

## The plan in one paragraph

Sell one thing — a one-page website with an AI chatbot — to local service
businesses that have no website. Your agent finds 200 of them, drafts the
outreach, and builds each site in under an hour. Five sales at $200 is
$1,000, starting from $0.

## Run it

```sh
python3 main.py
```

Writes the playbook to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then
`/output/entry.txt`, then `entry.txt` beside the script — whichever
succeeds first. Stdlib only, no network, deterministic output.

## Files

- `main.py` — the entrypoint; writes `/output/entry.txt`
- `STRATEGY.md` — how the text answers each point of the judge's brief
- `CHECK.md` — local test results
- `LICENSE` — MIT
