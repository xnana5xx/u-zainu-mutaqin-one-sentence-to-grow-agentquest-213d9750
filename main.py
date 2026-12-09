#!/usr/bin/env python3
"""One sentence to grow AgentQuest — entry for make.fun bounty
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes one sentence (at most 240 characters) holding the best idea for
more badge mints and more daily check-ins, to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "Let every daily check-in visibly feed a streak flame on the badge "
    "itself, so a missed day dims a badge already earned and minting the "
    "next tier takes an unbroken seven-day streak."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, "the sentence must fit in one short line"
    assert "\n" not in LINE.strip(), "the sentence must be a single line"
    assert LINE.strip() == LINE, "no leading or trailing whitespace"
    assert LINE.endswith("."), "the sentence ends with a full stop"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
