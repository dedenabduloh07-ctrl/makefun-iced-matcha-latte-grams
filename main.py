"""The perfect iced matcha latte, in grams, in under 500 characters."""
import os

RECIPE = (
    "Whisk 4g ceremonial matcha with 40g water at 75°C until glossy and "
    "lump-free. Stir 12g honey into 160g cold milk, fill a glass with 100g "
    "ice, pour in the milk, then slowly float the matcha over the back of "
    "a spoon for clean layers. Tip: water above 80°C makes matcha bitter; "
    "a 1:10 "
    "matcha-to-water ratio keeps it vivid and smooth."
)


def main():
    assert 1 <= len(RECIPE) <= 500
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
