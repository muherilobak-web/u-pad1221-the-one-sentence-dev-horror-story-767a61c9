"""The One-Sentence Dev Horror Story.

Writes one horror story for developers (a single sentence) to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR.
Deterministic, no network, no other writes.
"""

import os

LINE = (
    "I ran rm -rf in the folder I swore was a copy, watched production "
    "vanish line by line, and then remembered there was no backup and "
    "no undo."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
