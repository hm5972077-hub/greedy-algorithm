"""
Task 1 - Lab Device Reservation        (Lecture slide 21)
Algorithm : Activity Selection (greedy)
Greedy rule: sort the requests by FINISH time, then keep every request that
             starts after the last accepted one has finished.

Scenario : ONE 3D printer in the lab. Students ask for time slots.
Input    : student time requests (start, finish)
Output   : maximum number of bookings on that device
Cost     : O(n log n)

Extra    : the program also PROVES the greedy answer is optimal by trying
           every possible subset of requests (brute force) and comparing.
"""
from itertools import combinations

# (student, start, finish) - "HH:MM" strings
REQUESTS = [
    ("Ahmed",   "09:00", "10:30"),
    ("Mona",    "09:30", "11:00"),
    ("Youssef", "10:30", "12:00"),
    ("Sara",    "09:00", "12:30"),
    ("Karim",   "11:00", "13:00"),
    ("Nour",    "12:00", "14:00"),
    ("Omar",    "13:00", "15:00"),
    ("Hana",    "12:30", "13:30"),
    ("Tarek",   "14:00", "16:00"),
    ("Salma",   "15:00", "16:30"),
]


def minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def greedy_select(requests):
    ordered = sorted(requests, key=lambda r: minutes(r[2]))     # earliest finish first
    chosen, last_finish = [], -1
    for name, start, finish in ordered:
        if minutes(start) >= last_finish:                       # no overlap with last one
            chosen.append((name, start, finish))
            last_finish = minutes(finish)
    return chosen


def brute_force_best(requests):
    """Try ALL subsets and return the size of the biggest valid one."""
    best = 0
    for k in range(len(requests), 0, -1):
        for subset in combinations(requests, k):
            ordered = sorted(subset, key=lambda r: minutes(r[1]))
            if all(minutes(a[2]) <= minutes(b[1]) for a, b in zip(ordered, ordered[1:])):
                return k
    return best


def timeline(requests, accepted, day_start=9, day_end=17):
    """ASCII chart, 2 characters per 30 minutes."""
    slots = (day_end - day_start) * 2
    print("            " + "".join(f"{h:<4d}" for h in range(day_start, day_end)))
    for name, start, finish in sorted(requests, key=lambda r: minutes(r[1])):
        a = (minutes(start) - day_start * 60) // 30
        b = (minutes(finish) - day_start * 60) // 30
        booked = (name, start, finish) in accepted
        row = "  " * a + ("##" if booked else "..") * (b - a) + "  " * (slots - b)
        print(f"  {name:<8}  {row} {'BOOKED' if booked else 'rejected'}")


def main():
    print("=== Task 1: Lab Device Reservation (Activity Selection) ===\n")
    print("Device: 3D printer | Open: 09:00 - 17:00 | each block = 30 min\n")

    accepted = greedy_select(REQUESTS)
    timeline(REQUESTS, accepted)

    print(f"\nBooked students ({len(accepted)}):")
    for name, start, finish in accepted:
        print(f"  {name:<8} {start} -> {finish}")

    best = brute_force_best(REQUESTS)
    print(f"\nBrute force over all {2 ** len(REQUESTS)} subsets says the best is {best}.")
    assert len(accepted) == best, "greedy should match the optimum"
    for a, b in zip(accepted, accepted[1:]):
        assert minutes(a[2]) <= minutes(b[1]), "overlap!"
    print(f"Self-check passed: greedy = {len(accepted)} = optimal, no overlaps.")


if __name__ == "__main__":
    main()
