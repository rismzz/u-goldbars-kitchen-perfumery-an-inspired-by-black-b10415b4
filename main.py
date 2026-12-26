import os

RECIPE = """Midnight Roast — inspired-by Black Opium, 20g parfum (20% oils)
Weigh (0.01g scale) into dark glass:
1.30g black coffee CO2/absolute
1.00g vanilla oleoresin/absolute
0.50g cedarwood oil
0.35g jasmine absolute
0.30g orange blossom absolute
0.25g patchouli oil
0.20g pear accord
0.10g pink pepper oil
16.00g perfumer's alcohol (96% ethanol)
Method: cedar, patchouli, coffee, vanilla first; swirl till resins
loosen. Add jasmine, orange blossom, pear, then pink pepper last so
its sparkle survives. Half the alcohol, cap, shake 30s; rest, shake
again. Coffee stays bitter/dry against vanilla — no sugar, no milk —
white flowers lift the middle, pear only glints on top, woods ground it.
Macerate sealed, dark, cool 3-4 weeks; shake daily week 1. Chill
overnight, coffee-filter if cloudy, bottle, cure 1 more week.
Patch-test inner elbow, wait 24h; stop if itching/redness. Flammable;
avoid eyes, broken skin, heat, children; naturals carry allergens.
Original blend, not the
branded formula.
"""


def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in RECIPE.lower(), note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
