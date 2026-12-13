import os

TEXT = """Rosé Citrus at Dusk — DIY inspired-by perfume (10 ml spray)

Need: clean 10 ml spray bottle, dropper, 8 ml perfumer's alcohol (or high-proof vodka), oils below.

My twist: build it backwards, base first, so the sparkle sits on top.

1. Base: add 4 drops patchouli, 2 vetiver, 4 vanilla, 4 white musk. Swirl.
2. Heart: add 5 May rose, 4 jasmine, 3 lychee. Swirl again — this is the soft, fruity floral middle.
3. Top: add 6 Sicilian (sweet) orange, 4 bergamot for the bright opening.
4. Fill with the alcohol, cap, shake 20 seconds. Rest overnight in a dark cupboard, shake, then wear; it softens over 2–3 days. Too sharp? Add 1 ml alcohol. Too faint? Add 2 drops rose + 1 orange.

Patch-test on your wrist first; avoid sun on sprayed skin (citrus), and stop if it irritates."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
