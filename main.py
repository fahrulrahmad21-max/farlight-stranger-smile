"""make.fun bounty entry: One sentence that makes a stranger smile."""

import os

LINE = "Excuse me \u2014 you dropped your smile back there on the pavement, so I picked it up, tried it on, and now I can\u2019t give it back."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
