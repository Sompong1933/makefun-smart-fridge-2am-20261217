"""Write the smart fridge's 2 AM group-chat message to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Family update, 2:03 a.m.: visit four, still just staring, and "
    "the cheese drawer remains emotionally unavailable, exactly as "
    "at 1:51, 1:56, and 2:00."
)


def main() -> None:
    assert 0 < len(ENTRY) <= 180
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character entry")


if __name__ == "__main__":
    main()
