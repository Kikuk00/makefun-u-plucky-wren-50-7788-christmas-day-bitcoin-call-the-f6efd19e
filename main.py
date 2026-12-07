#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a short, grounded Bitcoin outlook ending with one price call
for Christmas Day 2026 to /output/entry.txt. Deterministic, stdlib only.
"""

import os

TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec, after a weekend flush to $40,953, "
    "its lowest since January 2024. Down 48% this year, 21% in a week. The "
    "damage was forced: the 4 Dec flush liquidated $2bn of leveraged positions, "
    "83% of them longs. US spot ETFs saw record $6.2bn net outflows in November "
    "and $1.8bn last week; holders sit on ~$28bn of unrealised losses (avg cost "
    "~$84,000). The Fed meets 8-9 Dec; all 93 economists polled expect a 25bp "
    "hike to 4.00-4.25%, so the hike is priced in. With forced sellers flushed, "
    "I expect a slow drift higher into Christmas, not a V-shape: the underwater "
    "ETF base caps the upside.\n\n"
    "Call: Christmas Day 2026: $51,000, range $44,000-$55,000, confidence 55%.\n\n"
    "Wrong if: BTC closes below $41,000, ETF outflows stay above $500m a day, "
    "or the Fed signals further hikes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
