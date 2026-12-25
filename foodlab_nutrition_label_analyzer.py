# per serving: kcal, protein g, fibre g, sugar g, satfat g, sodium mg, serving g
PRODUCTS = {
    "Instant Noodles": (380, 8, 2, 3, 7.5, 1680, 85),
    "Greek Yogurt":    (120, 15, 0, 6, 2.5, 65, 170),
    "Granola Bar":     (190, 4, 3, 12, 2.0, 95, 45),
    "Lentil Soup":     (210, 12, 9, 4, 0.5, 480, 300),
    "Cola 330ml":      (139, 0, 0, 35, 0.0, 15, 330),
}
DV = {"protein": 50, "fibre": 28, "sugar": 50, "satfat": 20, "sodium": 2300}

def analyse(p):
    kcal, protein, fibre, sugar, satfat, sodium, serving = p
    per100 = kcal / serving * 100
    score = (protein / DV["protein"] * 40 + fibre / DV["fibre"] * 40
             - sugar / DV["sugar"] * 35 - satfat / DV["satfat"] * 25
             - sodium / DV["sodium"] * 35)
    flags = []
    if sodium / DV["sodium"] > 0.4: flags.append("very high sodium")
    if sugar / DV["sugar"] > 0.4: flags.append("very high sugar")
    if satfat / DV["satfat"] > 0.3: flags.append("high saturated fat")
    if fibre / DV["fibre"] > 0.2: flags.append("good fibre source")
    if protein / DV["protein"] > 0.2: flags.append("good protein source")
    return per100, score, flags

def main():
    rows = sorted(((analyse(p), name, p) for name, p in PRODUCTS.items()),
                  key=lambda r: -r[0][1])
    print(f"{'Product':<18}{'kcal/100g':>10}{'Protein%DV':>11}{'Score':>7}  Flags")
    for (per100, score, flags), name, p in rows:
        print(f"{name:<18}{per100:>10.0f}{p[1]/DV['protein']*100:>10.0f}%{score:>7.0f}  {', '.join(flags) or '-'}")
    print("\nScore rewards protein+fibre, penalises sugar, saturated fat and sodium.")
    print("Per-100g calories expose energy-dense small servings (see the granola bar).")

if __name__ == "__main__":
    main()
