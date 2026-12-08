"""make.fun bounty entry: One sentence that makes a stranger smile.

Rebuilds the smile line from named parts so the setup, the pickup and
the punch land in order, then writes it to /output/entry.txt.
"""

import os

SETUP = "Excuse me \u2014 you dropped your smile back there on the pavement,"
PICKUP = "so I picked it up, tried it on,"
PUNCH = "and now I can\u2019t give it back."

LINE = SETUP + " " + PICKUP + " " + PUNCH

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# one sentence only, no links, no wallet addresses.
MAX_CHARS = 280
assert 1 <= len(LINE) <= MAX_CHARS, f"entry length {len(LINE)} outside 1-{MAX_CHARS}"
assert "\n" not in LINE, "entry must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
