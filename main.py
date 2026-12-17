import os

# Draft card, aimed at 600-950 characters: a real one-pan midnight dish
# from shelf staples, exact ratios, timed steps, one non-obvious tip.
CARD = """MIDNIGHT CHILI-PEANUT NOODLES — 12 min, serves 1 hungry human
You need: 90 g spaghetti (or any noodles); 1 tbsp peanut butter; 2 tsp soy sauce; 1 tsp vinegar; 1 tsp honey or sugar; 1/2 tsp chili flakes; 1/2 tsp garlic powder; 80 g frozen peas or canned chickpeas, drained; 60 ml hot pasta water, saved.
1. Boil noodles in 1.5 L water with 1 tsp salt, 1 minute shy of the packet time. Add peas/chickpeas for the last 2 minutes.
2. Meanwhile whisk peanut butter, soy, vinegar, honey, chili and garlic in your eating bowl until stiff.
3. Drain, saving the water. Whisk 3 tbsp of it into the sauce, one spoon at a time, until it turns glossy and pourable, like warm cream.
4. Tip noodles straight in, toss 30 seconds, splash in more water if it clings in clumps. Eat at once.
Pro tip: build the sauce in the bowl, not the pan — the noodles' own heat melts it smooth, and there is one less pan to wash at 1 a.m."""


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
