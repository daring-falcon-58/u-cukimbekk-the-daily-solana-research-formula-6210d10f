#!/usr/bin/env python3
"""The Daily Solana Research Formula — a practical AI workflow formula that
automates daily Solana market research and alerting.

The entry is a single 599-character formula (gate: 1-600 chars, UTF-8). It is
printed to stdout and written verbatim, plus a trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Selection: 13 candidates were written and scored 0-5 against each of the five
published judge criteria (see candidates.md). The winner (C13, 24/25) is a
clock-staged daily loop — 06:00 PULL from five named sources, 06:10 SCORE
against a 30-day z-score baseline with real thresholds, 06:20 DECIDE with an
explicit REVIEW/WATCH/SKIP rule, 06:30 ALERT via Telegram with instant
escalation, cooldown and dedup, and a FAILSAFE with retries, stale-data
paging, a feed-outage halt, and a cost cap. Every threshold below is a
number, not an adjective.
"""

import os
import sys

ENTRY = (
    "DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python + SQLite). 06:00 PULL: "
    "Jupiter Price API (SOL + top-20), Birdeye (vol/mcap, holder growth), "
    "Helius DAS (new pairs, mint/freeze), DexScreener (liquidity, txns), "
    "LunarCrush (sentiment). 06:10 SCORE: z-score vs 30d; flag vol/mcap>0.5, "
    "holders +20%/d, liq <$50k + vol spike. 06:20 DECIDE: 2+ flags=REVIEW, "
    "1=WATCH, 0=SKIP; GPT-4o-mini writes one line per REVIEW token. 06:30 "
    "ALERT: Telegram digest; instant if \u00b18%/1h or rug signal; 4h cooldown, "
    "hash dedup. FAILSAFE: retry 3x, stale >15min pages on-call, halt if 3 "
    "feeds down; Helius 100k/day, $5/day cap."
)

MAX_CHARS = 600  # sealed gate: entry.txt must be UTF-8 text, 1-600 chars
MAX_BYTES = 600  # the same text must also fit 600 bytes (U+00B1 is 2 bytes)


def validate_entry(entry: str) -> None:
    """Fail loudly on anything the sealed gate would refuse.

    Checks the char count, the UTF-8 byte count, that the formula is a
    single line, and that it carries no control characters or trailing
    whitespace — a bad formula must die here, not ship as an invalid file.
    """
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1-{MAX_CHARS}")
    encoded = entry.encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError(f"entry is {len(encoded)} bytes, gate allows 1-{MAX_BYTES}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in entry):
        raise ValueError("entry contains a control character")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")


validate_entry(ENTRY)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back and confirm the file holds exactly the printed formula,
    # then re-validate the on-disk text the same way the gate will.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt does not match the printed entry"
    validate_entry(written.rstrip("\n"))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
