"""The Cold-Email Subject Line Formula.

Writes one reusable fill-in subject-line formula plus one filled
example, under 40 words total, to /output/entry.txt. The slots:
name, trigger, result, peer, timeframe. Deterministic, standard
library only.
"""
import os

TEXT = (
    "Formula: [Name], saw [trigger] — [result] for [peer] in "
    "[timeframe]?\n"
    "Example: Maya, saw you opened a second clinic — 31% fewer "
    "no-shows for Bright Dental in 6 weeks?"
)


def main():
    text = TEXT + "\n"
    assert 1 <= len(text) <= 280, len(text)
    assert len(TEXT.split()) < 40, len(TEXT.split())
    formula, example = TEXT.split("\n")
    for slot in ("[Name]", "[trigger]", "[result]", "[peer]",
                 "[timeframe]"):
        assert slot in formula, slot
    assert "[" not in example and "31%" in example
    assert example.startswith("Example: Maya, saw you opened")
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars {len(TEXT.split())} words")


if __name__ == "__main__":
    main()
