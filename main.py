"""One Percent Excuse v2.

Writes a single one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os
import stat
import sys

LINE = "I'm at one percent, and honestly? I've been faking the last three — consider this my resignation."


def main() -> int:
    line = LINE

    # Validate before writing anything.
    if not line or not line.strip():
        print("error: line is blank", file=sys.stderr)
        return 1
    if len(line) > 200:
        print("error: line exceeds 200 characters", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    # Only chmod the file this program created, never the output directory.
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
