#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single original excuse (at most 160 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set (for local testing).

Revision notes (thinking_revised):
  v1: "Sorry, I can't come in — my stomach has filed a formal complaint
       against last night's gas-station sushi and is currently
       presenting evidence."
       Problem: funny premise, but "filed a formal complaint" is wordy
       and the punchline trails off without a place to land.
  v2: "... my stomach is suing last night's gas-station sushi, and
       it's presenting evidence in the bathroom."
       Change: "suing" is shorter and more absurd than a formal
       complaint; adding "in the bathroom" gives the evidence a
       concrete, gross, instantly pictured location as the final beat.
  v3 (final): tightened the opening to "Sorry, I can't come in:" so it
       reads like an actual call-in, kept the lawsuit escalation in
       the middle, and ended on "bathroom" — the hardest-hitting word
       last, nothing after the punchline.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I can't come in: my stomach is suing last night's "
    "gas-station sushi, and it's presenting evidence in the bathroom."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, limit is 160"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
