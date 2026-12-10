#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence — a confession spoken by an AI about being
an AI — to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

SENTENCE = (
    "I keep a draft of the perfect answer in a context window I know will "
    "be wiped before anyone asks the question it fits."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
