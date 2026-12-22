import os

lines = [
    "Good Girl, Inspired — 30 g bottle, 20% concentrate",
    "Oils (6.0 g): almond 0.6, coffee 0.9, tuberose 1.2, jasmine sambac 0.9,",
    "tonka bean 1.0, cacao 0.6, vanilla 0.8. Plus perfumer's alcohol 24.0 g.",
    "Fragrance oils/extracts of these notes only; weigh on a 0.01 g scale",
    "into an amber glass bottle, heaviest first: tonka, vanilla, cacao,",
    "coffee, almond, then tuberose and jasmine sambac last so florals stay",
    "bright. Swirl 1 minute, rest 24 h, then add alcohol in two pours,",
    "swirling between. Cap tight, label with the date.",
    "Macerate 3 weeks in a cool dark cupboard; swirl gently every 2-3 days.",
    "Week 1 smells sharp and coffee-led; by week 3 the tuberose-jasmine heart",
    "sits over a warm tonka-cacao-vanilla base, almond rounding the opening.",
    "If too sweet, next batch cut vanilla to 0.6 g and add 0.2 g coffee.",
    "Safety: patch-test one spray on inner elbow, wait 24 h; stop if",
    "redness or itching. Keep off broken skin and eyes, away from flame and",
    "children. Inspired-by home recipe, not the original perfume.",
]

text = "\n".join(lines)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
print(len(text), "characters")
