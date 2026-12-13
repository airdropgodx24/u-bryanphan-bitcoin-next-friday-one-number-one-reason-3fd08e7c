"""ONE-FUND BID — Bitcoin's fragile ETF bid, priced for Friday 18 December.

Writes the single judged line to /output/entry.txt.
The gate allows 1 to 160 characters of UTF-8 text.
"""

import os

LINE = (
    "BTC $46,850 on Friday 18 Dec: the $571m ETF inflow week was one fund, "
    "FBTC at $606m, already flipping to -$197m on 11 Dec after the Fed hike."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
