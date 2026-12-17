"""Ask again, slower.

Prompt engineer is the most modern job on the list, so the line
translates it into grandma's own technology: asking nicely, then
asking again slower. The robot being confidently wrong is the laugh
and the truth of the job at once - the work is mostly re-asking
until the answer is right. Twenty-one words, one sentence, no
jargon beyond the job title itself.

Rejected drafts: a cloud engineer keeping photo albums in an
invisible warehouse (clear, softer laugh), and a data analyst
counting other people's shopping (the field's most worn angle).
"""

import os
from pathlib import Path

# Sealed gate: entry.txt is 1-200 chars; the judge brief adds one
# sentence of at most 25 words explaining a modern job to grandma.
GATE_MAX_CHARS = 200
GATE_MAX_WORDS = 25

LINE = (
    "Grandma, I'm a prompt engineer: I ask a very smart robot nicely, "
    "it answers confidently wrong, and I ask again slower."
)


def deliver() -> Path:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    payload = LINE + "\n"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no leading or trailing whitespace"
    assert LINE.isascii(), "plain ASCII, no smart punctuation"
    assert 1 <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, gate is {GATE_MAX_CHARS}"
    )
    assert len(LINE.split()) <= GATE_MAX_WORDS, "at most 25 words"
    assert LINE.endswith("."), "the sentence must end with a period"
    assert LINE.count(".") == 1, "exactly one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(LINE) + 1} chars, {len(LINE.split())} words)")
