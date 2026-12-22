# Kitchen perfumery, inspired-by recipe.
import os

# Revised: jasmine kept at 10% dilution, pear note added for the opening.
RECIPE = """J'adore, Inspired — beginner 30 ml batch from the public notes.

Weigh into a clean glass bottle: perfumer's alcohol 24.5 g, ylang-ylang oil 0.6 g, jasmine sambac absolute at 10% dilution 0.9 g, rose absolute at 10% 0.7 g, pear accord (or pear ester at 10%) 0.5 g, melon accord at 10% 0.3 g, vanilla extract 0.8 g, cedarwood oil 0.4 g, musk accord 0.3 g.

Steps: base first (musk, cedar, vanilla), then the flowers (ylang, jasmine, rose), then pear and melon on top, and fill with alcohol. Cap, shake gently 30 seconds, label with the date. Rest dark, shake daily for a week, macerate 3-4 weeks total; the fruit softens into the white flowers. Too sharp? Wait another week before adding anything.

Safety: patch-test one drop on the inner forearm, wait 24 hours, stop if it itches or reddens. Keep from eyes, broken skin, children and flames. A home experiment inspired by the public notes, not a copy of the original."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)

if __name__ == "__main__":
    main()
