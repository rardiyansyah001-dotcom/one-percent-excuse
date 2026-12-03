#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes the excuse a laptop gives for dying at one percent battery:
one line, first person, to /output/entry.txt.
"""

import os
import stat

LINE = "I survived on one percent for two hours out of pure spite. You're welcome. Goodbye."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Only the file this program created; never the output directory itself.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
