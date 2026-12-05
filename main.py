"""Friday Production Excuse-Off entry.

Writes one funny one-line developer excuse for breaking production on a
Friday to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic, no network.
"""

import os

ENTRY = (
    "My Friday 4:55 deploy passed every test except the one where real "
    "users show up — which, in my defence, was never in the ticket."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
