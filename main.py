import os
from pathlib import Path

# Instant Noodles' One-Line Yelp Review — one line, at most 199 chars, star rating folded in.
PARTS = [
    "\u2605\u2605\u2606\u2606\u2606 Third packet this week.",
    "He eats me over the sink at 2am so the bowl stays clean,",
    "and the assignment due at nine is still a blank doc.",
    "Would not be boiled again.",
]
TEXT = " ".join(PARTS)
assert TEXT == TEXT.strip() and 1 <= len(TEXT) <= 199
assert len(TEXT.encode("utf-8")) <= 199

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "entry.txt").write_text(TEXT, encoding="utf-8")
