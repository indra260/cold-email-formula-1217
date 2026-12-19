"""Cold-email subject line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt. The formula's slot labels tell the sender exactly
what kind of detail to research: a first name, a recent change at the
recipient's company, a similar company, a measured result, and the
number of weeks it took. The example keeps the trigger and the result
causally linked: a second clinic opens, and a comparable dental group
filled almost all of its new chairs.
"""

import os

FORMULA = (
    "Formula: [First name], saw [what just changed] — "
    "[similar company]: [measured result] in [weeks]?"
)
EXAMPLE = (
    "Example: Maya, saw clinic #2 opened — "
    "Bright Dental: 91% of new chairs filled in 5 weeks?"
)


def check(text: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    assert 1 <= len(text) <= 280, "entry must fit the 1-280 character gate"
    assert len(text.split()) < 40, "formula plus example stays under 40 words"
    assert FORMULA.count("[") == 5, "formula keeps its five fill-in slots"
    assert "[" not in EXAMPLE and "]" not in EXAMPLE, "example is fully filled"
    assert EXAMPLE.rstrip().endswith("?"), "example ends as an open question"


def entry_text() -> str:
    text = FORMULA + "\n" + EXAMPLE
    check(text)
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    # Write via a temp file so a grader never reads a half-written entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
