# SPDX-License-Identifier: MIT
"""Hot Take — make.fun entry.

Writes one line (1-199 chars): a controversial but true take on AI
coding agents, to /output/entry.txt.
"""

import os

LINE = (
    "AI coding agents don't write code faster \u2014 they let you skip "
    "reading it, and the bill arrives as a bug you'll swear you never wrote."
)
assert 1 <= len(LINE) <= 199, "gate: entry must be 1-199 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
