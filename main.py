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

    # Validate before writing anything. Report the actual length and the
    # exact rule that failed so a bad line is diagnosable at a glance.
    if not line or not line.strip():
        print(
            f"error: line is blank (length {len(line)} chars, 0 non-space chars)",
            file=sys.stderr,
        )
        return 1
    if len(line) > 200:
        print(
            f"error: line too long: {len(line)} chars exceeds the 200-char limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print(
            f"error: line must be a single line: found a newline in a "
            f"{len(line)}-char line",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    # Read back what was written and refuse to report success on a
    # partial or corrupted write.
    with open(entry_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != line + "\n":
        print(
            f"error: read-back mismatch: wrote {len(written)} chars, "
            f"expected {len(line) + 1} chars",
            file=sys.stderr,
        )
        return 1

    # Only chmod the file this program created, never the output directory.
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
