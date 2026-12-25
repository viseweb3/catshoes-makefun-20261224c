"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

A tiny landlord, two warm shoes, three rejected treats, and a
formal eviction notice returned unopened by the tenant in residence.
"""

import os
from pathlib import Path

ENTRY = (
    "Running late: my cat has claimed both warm shoes, is staring like a "
    "tiny landlord, and has rejected three treats and a formal eviction notice."
)


def main() -> None:
    # Cap is 159 chars for this contest; keep it to the single line.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 159
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
