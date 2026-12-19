"""Cold-email subject-line formula entry.

Writes one reusable fill-in formula plus one filled example
(under 40 words total) to the output directory.
"""

import os

ENTRY = (
    "Formula: Found [number] [flaws] in your [asset] "
    "\u2014 want the one-page list? "
    "Example: Found 7 broken links in your help center "
    "\u2014 want the one-page list?"
)


def main():
    # Gate limits: under 40 words total, 1-280 characters.
    assert len(ENTRY.split()) < 40
    assert 1 <= len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
