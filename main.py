"""Write the single line from ENTRY_TEXT.md to OUT_DIR/entry.txt."""

import os
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
ENTRY_FILE = SCRIPT_DIR / "ENTRY_TEXT.md"


def main() -> None:
    """Read the trimmed entry line and write it to entry.txt under OUT_DIR."""

    with ENTRY_FILE.open(encoding="utf-8") as source:
        line = source.readline().strip()
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
