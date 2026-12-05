#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

The contest asks for one punchy sentence predicting what Bitcoin and
AI agents do next week (7–13 December 2026). Grounded in the market
as of 5 December 2026: Bitcoin crashed below $50,000 on 4 December,
touching a low near $42,000 and trading around $45,000 on 5 December,
down roughly 15% in 24 hours. This entry calls a relief bounce back
to $50,000 — and blames the crash on the AI agents themselves.

The entry is one sentence of at most 280 characters; the asserts
below enforce the gate before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 157 characters — BTC back to $50,000 by Friday, 11 December.
ENTRY = "Bitcoin claws back to $50,000 by Friday while the AI agents that panic-sold it at $42,000 open a support ticket asking the blockchain for a refund and a hug."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave entry.txt
    # world-readable (0644) so it is never refused as unreadable.
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    write_entry()
