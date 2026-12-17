import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], saw [specific trigger] — [measurable result] in [timeframe]?\n"
    "Example: Maya, saw your second Austin clinic opening — fill its 40 weekly appointments in 30 days?"
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
