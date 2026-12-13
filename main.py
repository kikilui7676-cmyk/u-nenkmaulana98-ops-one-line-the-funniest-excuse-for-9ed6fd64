import os
from pathlib import Path

OPENING = "Sorry, my ex and I had a 6 a.m. custody hearing"
SUBJECT = "over Kevin, our fern."
PUNCH = "I lost weekends."


def main() -> None:
    line = f"{OPENING} {SUBJECT} {PUNCH}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
