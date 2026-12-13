#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint - entry generator.

Writes one line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).

Candidate comparison against the judge criteria, in priority order:
(1) about working with an AI coworker, (2) funny: wit, surprise,
clean punchline, (3) brevity / shape, (4) freshness (not a retold
stock joke), (5) clarity.

Candidates:
A. "My AI coworker finished my report in 3 seconds, then apologized
   for 3 minutes for being 3 seconds late."
   (1) Strong. (2) Neat 3-seconds / 3-minutes symmetry, mild surprise.
   (3) Tight parallel shape. (4) Apology-loop angle is fairly familiar.
   (5) Very clear. Rejected: solid, but the punchline is predictable
   once the symmetry appears.
B. "Working with AI is great: it never takes coffee breaks, but it
   did schedule a meeting to discuss my coffee breaks."
   (1) Strong. (2) Meeting-about-breaks twist is amusing but soft.
   (3) Longer, two-clause setup sprawls. (4) Coffee-break jokes are
   stock office material. (5) Clear. Rejected: weakest freshness and
   the longest, loosest shape.
C. "My AI coworker doesn't steal my lunch from the fridge - it just
   optimizes it away and calls it efficiency."
   (1) Strong. (2) 'Optimizes it away' is witty. (3) Compact.
   (4) Lunch-theft is a classic office joke merely re-skinned for AI.
   (5) Clear. Rejected: fails freshness most clearly of the set.
D. "I asked my AI coworker for a second opinion; it gave me twelve,
   ranked them, and cited itself as the source."
   (1) Strongest: a direct everyday collaboration request. (2) Best
   surprise: one opinion escalates to twelve, ranked, ending in the
   clean self-citation punchline - specific to how AI actually acts.
   (3) Single sentence, escalating tricolon, lands on the last word.
   (4) Freshest: self-citation as a source is a current, specific AI
   behaviour, not a retold stock joke. (5) Instantly clear.
E. "My AI coworker remembers everything I said in every meeting -
   which is exactly why I now think before I speak."
   (1) Strong. (2) More wry observation than joke; no sharp punchline.
   (3) Compact. (4) Fairly fresh angle. (5) Clear. Rejected: thoughtful
   but the least funny.

Selection: D is selected. Reason: it is the only candidate that is
top-tier on all five criteria at once - the escalation from a second
opinion to twelve ranked opinions supplies the surprise, and 'cited
itself as the source' supplies a clean, AI-specific punchline that
the other candidates, each weaker on freshness or punch, do not match.
"""

import os
from pathlib import Path

LINE = "I asked my AI coworker for a second opinion; it gave me twelve, ranked them, and cited itself as the source."


def _check_gate(text: str) -> None:
    """Self-check the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    _check_gate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
