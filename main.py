"""Christmas Day Bitcoin Call, variant 3.

Writes a short, verified Bitcoin outlook to /output/entry.txt.
Angle: the December macro calendar (Fed decision 9 Dec, CPI 10 Dec),
the record $9.5B Deribit options expiry on Christmas Day itself,
and ETF redemption exhaustion. Pure stdlib, deterministic, no network.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,700 on 7 Dec 2026, after a $40,800 low on "
    "5 Dec, its weakest since Jan 2024, after a 23% weekly slide. The "
    "calendar now rules. The Fed decides rates on 9 Dec, with a 25bp hike "
    "to 4.00-4.25% priced at about 95% odds, and November CPI lands "
    "10 Dec; a hawkish dot plot kills a Santa rally. "
)

ENTRY_TEXT += (
    "Then $9.5B of Deribit options expire on Christmas Day itself, max "
    "pain $65,000, puts dearer than calls, so dealers sell rallies toward "
    "$50,000 and pin price near the implied median of $47,900. "
    "ETF redemptions drag on: $1.38B left in December's first four "
    "sessions after a record $6.2B November exit. Call: Bitcoin closes "
    "Christmas Day 2026 at $44,000, in a $39,000 to $50,000 range, 55% "
    "confidence. Wrong if BTC holds above $49,215, the Fed pauses, or "
    "ETFs post two straight inflow days."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
