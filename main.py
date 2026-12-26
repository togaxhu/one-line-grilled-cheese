"""Write the one-line grilled cheese recipe to the output directory."""
import os
from pathlib import Path

MAX_CHARS = 200
ENTRY = "Mayo edge-to-edge outside 2 thick sourdough slices, 30g each grated Gruyère + sharp cheddar, Dijon inside, covered low 3 min/side till deep gold — trick: cheese to edges crisps into a lacy skirt."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
