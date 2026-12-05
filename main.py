"""Wipe Production excuse entry (program/v1).

Writes a single spoken line -- the excuse a developer blurts out in the
first second after wiping production -- to /output/entry.txt.

The line is a fixed, deterministic string: no input data, no network, no
randomness, so two runs produce byte-identical output.
"""

import os

# The excuse: three beats. The speaker did everything right (staging,
# fresh backup); the chain ends on a reversal -- the rescue tool itself,
# Mara's rollback script, is what dropped prod.
LINE = "I ran migration 0047 on staging twice, the backup was only 40 minutes old, and then Mara's rollback script dropped prod."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
