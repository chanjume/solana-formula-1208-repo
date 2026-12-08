#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt.
"""

import os

ENTRY = (
    "06:00 UTC: pull Birdeye top-100 gainers and Helius new mints; "
    "rank by 24h volume over $500k and holder growth over 15%. "
    "07:00: scan LunarCrush sentiment, flag mentions over 3 sigma. "
    "Alert only when 2 of 3 fire \u2014 volume spike, holder surge, "
    "sentiment spike \u2014 and dedupe by mint for 24h. "
    "18:00: recheck; kill any alert on a 30% drawdown. "
    "Tools: Helius webhooks, Birdeye API, Telegram bot, "
    "one alert per mint per day."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-600 chars.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 600, "entry out of gate: %d chars" % len(ENTRY)
    assert encoded.decode("utf-8") == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)
    print(ENTRY)
    print("chars:", len(ENTRY))


if __name__ == "__main__":
    main()
