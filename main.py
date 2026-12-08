"""The Daily Solana Research Formula — make.fun entry.

Validates the one-line daily Solana research formula against the
competition gate (1-600 characters, single line, not only whitespace)
and writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

ENTRY = (
    "Daily 07:00 UTC: 1) Pull SOL price + 24h change (CoinGecko), "
    "Jupiter DEX volume, Helius RPC tx count + active addresses, "
    "Birdeye trending tokens, LunarCrush X sentiment; "
    "2) Score 0-3 each vs thresholds: SOL ±5%, volume 2x 7d avg, "
    "new token <$1M mcap with >$100k 1h volume; "
    "3) GPT-4o-mini summarises top 3 movers + risks; "
    "4) Alert Telegram only on score >=7 or SOL move >5%, "
    "dedupe token+signal 6h, 30min cooldown; "
    "5) Log SQLite, cache feeds 5min, cap 50 API calls/day, "
    "retry 3x exponential backoff, on failure page PagerDuty; "
    "quiet Sundays: run checks, send digest only if score >=9."
)

MIN_LEN = 1
MAX_LEN = 600


def main() -> int:
    if ENTRY != ENTRY.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (MIN_LEN <= len(ENTRY) <= MAX_LEN):
        print(
            f"error: entry is {len(ENTRY)} characters, must be {MIN_LEN}-{MAX_LEN}",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY.encode("utf-8")  # gate requires UTF-8 text
    with open(path, "wb") as f:
        f.write(payload)
    # Round-trip check: what landed on disk must be exactly the entry,
    # with no trailing newline added.
    with open(path, "rb") as f:
        if f.read() != payload:
            print("error: written entry.txt does not match the entry", file=sys.stderr)
            return 1
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
