[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/Maden091/fridge-grumbles/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/Maden091/fridge-grumbles/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

# fridge-grumbles

A single-line 2 a.m. refrigerator grumble for the make.fun bounty `u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5`.

## What It Does

`main.py` validates and emits one 12–14 word complaint from the refrigerator's point of view:

- Prints the line to `stdout`.
- Writes the exact same line (UTF-8, single trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt` when `MAKEFUN_OUTPUT_DIR` is unset or empty.
- Creates the output directory automatically if it does not exist.
- Exits with a `ValueError` if the line is empty, spans multiple lines, or falls outside 12–14 words.

## Usage

Run with the default `/output` directory:

```bash
python3 main.py
```

Run from another working directory with a temporary output folder:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/fridge-grumbles-test python3 /path/to/main.py
cat /tmp/fridge-grumbles-test/entry.txt
```

## Requirements

- Python 3.8+ (standard library only; no external packages).

## License

MIT — see [LICENSE](LICENSE).
