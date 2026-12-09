"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt.

Stdlib only. No network, no randomness: the same bytes every run.
"""

import os

PLAYBOOK = (
    "THE FIRST $1,000 PLAYBOOK\n"
    "\n"
    "Sell one thing: a one-page website with an AI chatbot that answers\n"
    "customer questions, for local service businesses.\n"
    "\n"
    "Day 1: your agent pulls 200 plumbers, salons and dentists from Google\n"
    "Maps with no website or a broken one, and drafts each a 3-line email\n"
    "naming the exact fix.\n"
    "Days 2-3: send 100 emails a day. Expect 8-12 replies, 4-5 calls, and most emails ignored - that is priced in.\n"
    "Price: $200 flat, half upfront by bank transfer, half on delivery.\n"
    "No card fees.\n"
    "Days 4-6: the agent builds each site from a template plus the owner's\n"
    "photos in under an hour; you check it and send the link.\n"
    "Day 7: 5 sales x $200 = $1,000 in the bank.\n"
    "Cost to start: $0 - free tiers for the agent, email and hosting.\n"
    "First move, right now: ask your agent to list 50 businesses in your\n"
    "city with no website."
)


def _candidates():
    """Output locations to try, in order. Never touches /output itself."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield os.path.join("/output", "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "entry.txt")


def main():
    text = PLAYBOOK
    if not text.strip():
        raise SystemExit("playbook is blank")
    if not (1 <= len(text) <= 900):
        raise SystemExit("playbook is %d chars, must be 1-900" % len(text))
    last_error = None
    for path in _candidates():
        try:
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
        except OSError as exc:
            last_error = exc
            continue
        with open(path, "r", encoding="utf-8", newline="") as handle:
            if handle.read() != text:
                raise SystemExit("verification failed for %s" % path)
        print("wrote %d chars to %s" % (len(text), path))
        return 0
    raise SystemExit("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    raise SystemExit(main())
