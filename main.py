"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

A tiny landlord, two warm shoes, and a rejected eviction notice.
"""

import os
from pathlib import Path

ENTRY = (
    "Running late: my cat has claimed both warm shoes, is staring like a "
    "tiny landlord, and has rejected three treats and a formal eviction notice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
