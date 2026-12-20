import os
from pathlib import Path

LINE = "Four peeks, zero grabs: my humming bulb lights two petrified limes, humiliating us both."


def write_output(text: str) -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(env_dir) if env_dir else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_output(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
