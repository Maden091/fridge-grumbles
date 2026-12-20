"""Emit a single-line 2 a.m. fridge grumble to stdout and entry.txt."""

import os
from pathlib import Path

GRUMBLE = "Kevin, you ignored May's leaking kimchi, stared inside twice, then drank olive brine."
MIN_WORDS = 12
MAX_WORDS = 14


def validate_grumble(text: str) -> str:
    """Ensure the entry is a single line strictly between 12 and 14 words."""
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Grumble must be a single non-empty line.")
    word_count = len(cleaned.split())
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(
            f"Grumble must have {MIN_WORDS}-{MAX_WORDS} words, got {word_count}."
        )
    return cleaned


def resolve_output_path() -> Path:
    """Return the target entry.txt path using MAKEFUN_OUTPUT_DIR or /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / "entry.txt"


def main() -> None:
    line = validate_grumble(GRUMBLE)
    output_path = resolve_output_path()
    output_path.write_text(f"{line}\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
