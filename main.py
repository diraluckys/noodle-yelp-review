"""Your Instant Noodles' One-Line Yelp Review — make.fun bounty entry.

One line under 200 characters, star rating folded in: the noodles review
the human. Writes the line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), falling back to ./entry.txt.
"""

import os

ENTRY = (
    "★★☆☆☆ Third packet this week. He eats me over the sink at 2am so the "
    "bowl stays clean, and the assignment due at nine is still a blank doc. "
    "Would not be boiled again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
