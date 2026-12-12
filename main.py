"""Write the honest one-line restart popup to the output directory.

The gate wants /output/entry.txt holding 1-199 characters of UTF-8 text;
MAKEFUN_OUTPUT_DIR overrides the directory for local grading runs.
"""

import os

LINE = (
    "Restart required: I waited until your thesis was unsaved, 47 tabs open, "
    "and you'd typed 'per my last email.' The update makes one icon rounder. "
    "[Restart now] [Snooze until I'm busier, coward]"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
