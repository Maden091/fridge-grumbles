"""Entrypoint for What the Fridge Grumbles at 2 AM (v2)."""

from pathlib import Path
import os

GRUMBLE = (
    "Stop staring, Dave; I'm burning electricity so your expired salsa can outlive your houseplants."
)


def resolve_output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    out_path = resolve_output_path()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(GRUMBLE + "\n", encoding="utf-8")
    print(GRUMBLE)


if __name__ == "__main__":
    main()
