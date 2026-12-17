"""Kitchen Candle: inspired-by Mahogany Teakwood recipe (pure stdlib)."""
import os

TEXT = """Frosted Woods Kitchen Candle (inspired-by, from public notes only)
Makes one 224 g candle in a 240 ml heat-safe jar.
You need: 200 g soy-coconut wax flakes; 24 g fragrance oil total (12% load):
10 g mahogany, 7 g black teakwood, 4 g dark oak, 3 g frosted lavender;
one CD-14 cotton wick (for 70-75 mm jars), wick sticker, thermometer.
1. Stick the wick dead-center; warm the jar so the pour sets smooth.
2. Melt wax in a double boiler to 75 C, never over direct heat.
3. Off heat at 70 C, stir in all 24 g fragrance for a full 2 minutes:
lavender lifts first, mahogany and teakwood carry the heart, oak grounds it.
4. Cool to 57 C, pour slowly down the wick, tap out bubbles, center the wick.
5. Set 24 hours untouched, trim wick to 6 mm, cure 7 days before first burn
so the woods marry instead of shouting separately.
Safety: burn on a heat-proof tray, max 4 hours, never leave it unattended,
and stop when 12 mm of wax remains so the jar cannot overheat."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
