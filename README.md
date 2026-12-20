# What the Fridge Grumbles at 2 AM (v2)

A sharp, single-line monologue written from the perspective of an exhausted refrigerator at 2 AM.

## Usage

Run `python3 main.py` with an optional `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
```

The script writes the one-liner to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt` when unset) and prints the same line to stdout.

## Output

Current line:

> Stop staring, Dave; I'm burning electricity so your expired salsa can outlive your houseplants.

## License

MIT — see [LICENSE](LICENSE).
