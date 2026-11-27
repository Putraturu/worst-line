import os
from pathlib import Path

# Entry text authored via an OpenCode session (opencode/hy4-flash-free) in ENTRY_TEXT.md.
LINE = Path(__file__).with_name("ENTRY_TEXT.md").read_text(encoding="utf-8").strip()


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
