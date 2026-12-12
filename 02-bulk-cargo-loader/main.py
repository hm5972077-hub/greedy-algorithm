"""
Task 2 - Bulk Cargo Loader             (Lecture slide 34)
Algorithm : Fractional Knapsack (greedy)
Greedy rule: load first the cargo with the highest VALUE PER KG.
             Bulk cargo (grain, fertilizer, liquids) can be loaded in ANY amount,
             so the last item may be loaded only partly.

Input : items (weight in kg, value in EGP) and the truck limit
Output: kg to load from each item + total value
Cost  : O(n log n)
"""
from fractions import Fraction

TRUCK_LIMIT = 1000  # kg

# (name, kind, weight_kg, value_EGP)
ITEMS = [
    ("Wheat",       "grain",     400, 1200),
    ("Fertilizer",  "powder",    300, 1500),
    ("Sugar",       "grain",     250, 1000),
    ("Olive oil",   "liquid",    200, 2400),
    ("Rice",        "grain",     350, 1100),
    ("Cement",      "powder",    500,  600),
]


def load_truck(items, limit):
    """Return (loads, total_value). loads = [(name, kg, value)]."""
    ranked = sorted(items, key=lambda it: Fraction(it[3], it[2]), reverse=True)
    loads, free, total = [], Fraction(limit), Fraction(0)
    for name, _kind, weight, value in ranked:
        if free == 0:
            break
        kg = min(Fraction(weight), free)                 # whole item, or whatever space is left
        gain = Fraction(value) * kg / weight             # value is proportional to the kg taken
        loads.append((name, kg, gain))
        free -= kg
        total += gain
    return loads, total


def bar(part, whole, width=40):
    filled = round(width * float(part) / float(whole))
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def main():
    print("=== Task 2: Bulk Cargo Loader (Fractional Knapsack) ===\n")
    print(f"Truck limit: {TRUCK_LIMIT} kg\n")
    print(f"{'Item':<12}{'Kind':<9}{'kg':>6}{'EGP':>7}{'EGP/kg':>9}")
    for name, kind, w, v in sorted(ITEMS, key=lambda i: i[3] / i[2], reverse=True):
        print(f"{name:<12}{kind:<9}{w:>6}{v:>7}{v / w:>9.2f}")

    loads, total = load_truck(ITEMS, TRUCK_LIMIT)

    print("\nLoading order (best EGP/kg first):")
    used = Fraction(0)
    for name, kg, gain in loads:
        used += kg
        full = next(w for n, _k, w, _v in ITEMS if n == name)
        note = "" if kg == full else f"   <- only {float(kg):.0f} of {full} kg (fractional)"
        print(f"  {name:<12}{float(kg):>7.1f} kg  +{float(gain):>8.1f} EGP{note}")

    print(f"\nTruck: {bar(used, TRUCK_LIMIT)} {float(used):.0f}/{TRUCK_LIMIT} kg")
    print(f"Total value: {float(total):.2f} EGP")

    assert used == TRUCK_LIMIT
    assert total == Fraction(39800, 7)
    print("Self-check passed: truck is exactly full, value = 5685.71 EGP.")


if __name__ == "__main__":
    main()
