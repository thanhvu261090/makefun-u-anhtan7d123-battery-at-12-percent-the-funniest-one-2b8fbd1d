"""Battery at 12 Percent: write one punchy excuse line to entry.txt.

Deterministic and stdlib-only: the entry is a fixed single line of at most
140 characters, written as UTF-8 to MAKEFUN_OUTPUT_DIR (default /output)
and also printed to stdout.

Finisher note: the joke flips the percentage -- 12% is not the battery
giving up, it is the owner's patience running out, and the scrolling in
bed is what spent the last of it.  One line, one hit, nothing wasted.
"""

import os

ENTRY = "12% wasn't my remaining battery, it was my remaining patience — and you just spent it scrolling in bed."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
