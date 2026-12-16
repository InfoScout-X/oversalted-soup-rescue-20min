"""Save the Oversalted Soup.

Gate: /output/entry.txt, UTF-8, 1-780 characters; brief caps 120 words.
Fix is dilution plus unsalted bulk; acid and fat only rebalance.
"""

import os

# Revised: freezing the ladled broth keeps the rescue from wasting food.

ENTRY = (
    "For a 3-litre pot:\n"
    "1. Ladle out 750 ml of salty broth; freeze it as seasoning for another day.\n"
    "2. Add 750 ml hot unsalted water or stock, 300 g diced potato and carrot, and simmer 10 minutes.\n"
    "3. Stir in 1 tablespoon olive oil, 1 teaspoon lemon juice and a pinch of sugar; taste.\n"
    "4. Still salty? Swap another 250 ml broth for unsalted water, simmer 3 minutes, taste again.\n"
    "Why it works: dilution spreads the same salt through more unsalted soup; "
    "acid and fat only soften how salty each spoonful tastes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
