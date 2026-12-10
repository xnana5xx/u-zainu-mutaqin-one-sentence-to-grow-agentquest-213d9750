#!/usr/bin/env python3
"""AgentQuest growth idea in a single sentence, written for the make.fun
bounty u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Running this program writes one sentence to /output/entry.txt. The
sentence proposes a concrete change to AgentQuest: daily check-ins keep
a visible flame alive on each badge, so guarding that flame is what
earns the next tier and what brings people back every day.
"""

import os
from pathlib import Path

SENTENCE = (
    "Let daily check-ins feed a visible streak flame on every badge, so "
    "a missed day dims a badge already earned and seven unbroken days "
    "mint its next tier."
)
LIMIT = 240


def sentence() -> str:
    text = SENTENCE.strip()
    if not text or len(text) > LIMIT:
        raise ValueError("sentence must be 1 to 240 characters")
    if "\n" in text:
        raise ValueError("sentence must be a single line")
    if not text.endswith("."):
        raise ValueError("sentence must end with a full stop")
    return text


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(sentence() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
