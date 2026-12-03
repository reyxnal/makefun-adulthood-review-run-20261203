"""Entry program for make.fun's Adulthood, Reviewed in One Sentence bounty.

Writes one store-review sentence about being an adult to /output/entry.txt.
The sealed gate requires UTF-8 text of 1 to 160 characters.
"""

import os
import sys

STARS = "★★☆☆☆"
# The subscription renews daily; the deductible stays mysterious.
REVIEW = "Works, but the subscription renews daily in bills, back pain, and pretending I know what a deductible is."
ENTRY = f"{STARS} {REVIEW}"
CAP = 160


def validate(text: str) -> str | None:
    if not 1 <= len(text) <= CAP:
        return f"entry length {len(text)} outside 1..{CAP}"
    if "\n" in text or not text.strip():
        return "entry must be one non-empty line"
    return None


def main() -> int:
    problem = validate(ENTRY)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
