import os

RECIPE = """Mademoiselle at Dawn (10 ml roll-on, inspired by Coco Mademoiselle)
Need: 10 ml roller bottle, fractionated coconut oil, droppers (EO = essential oil). Use skin-safe fragrance oils.
Add in order - base: patchouli EO 4 drops, vetiver EO 2, vanilla fragrance oil 6, white musk fragrance oil 6; heart: May rose fragrance oil 6, jasmine fragrance oil 4, lychee fragrance oil 6; top: Sicilian orange EO 4, bergapten-free bergamot EO 4. Twist: extra lychee plus soft vanilla-musk makes the rose sparkle, never syrupy.
Top up with ~8 ml coconut oil, cap, roll bottle between palms 30 seconds. Rest dark/cool 7 days, rolling daily; best after 14 days.
Use: 1 swipe per wrist/neck; do not rub. Patch-test 24h first; avoid broken/irritated skin and eyes. Original blend, not the commercial formula."""


def main() -> None:
    if not 1 <= len(RECIPE) <= 800 or not RECIPE.strip():
        raise ValueError(f"Recipe must be 1-800 non-blank characters, got {len(RECIPE)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
