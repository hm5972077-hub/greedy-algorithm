# Greedy Algorithms - Assignment, Set 2 (6 Tasks)

**Course:** Algorithms Analysis 2026 - Greedy Algorithms lecture
**Language:** Python 3 (standard library only, no installs)

A second set of six tasks. Each one comes from the same "Project ideas" slide as before
(21, 34, 49, 63, 101, 102) but implements a **different project idea** from that slide.
Every program finishes with a **self-check** (`assert`), and several add an extra proof or comparison.

| # | Task | Lecture slide | Algorithm | Greedy rule |
|---|------|:---:|-----------|-------------|
| 1 | [Lab Device Reservation](01-lab-device-reservation/main.py) | 21 | Activity Selection | Earliest finish time first |
| 2 | [Bulk Cargo Loader](02-bulk-cargo-loader/main.py) | 34 | Fractional Knapsack | Highest value per kg first |
| 3 | [DNA Sequence Compressor](03-dna-sequence-compressor/main.py) | 49 | Huffman Coding | Merge the two least frequent bases |
| 4 | [Server Log Merger](04-server-log-merger/main.py) | 63 | Optimal Merge Patterns | Merge the two smallest logs first |
| 5 | [Wi-Fi Mesh Planner](05-wifi-mesh-planner/main.py) | 101 | Prim (MST) | Cheapest cable that reaches a new point |
| 6 | [Cairo Metro Route Finder](06-cairo-metro-route-finder/main.py) | 102 | Dijkstra | Settle the closest unsettled station |

## How to run

```bash
python run_all.py                       # run all six
cd 01-lab-device-reservation && python main.py
```

Tasks 3 and 6 accept your own input:

```bash
python 03-dna-sequence-compressor/main.py ACGTTGCAAATG     # your own DNA
python 03-dna-sequence-compressor/main.py --file dna.txt
python 06-cairo-metro-route-finder/main.py Maadi Giza       # fastest route
python 06-cairo-metro-route-finder/main.py Maadi Giza --stops   # fewest stations
```

## What each task shows

### 1. Lab Device Reservation - slide 21
One 3D printer, ten students asking for time slots. Sort by finish time and keep every request that does not overlap.
The program draws an ASCII timeline and then **proves optimality**: it tries all 1,024 subsets of requests by brute force
and checks that the greedy answer (4 bookings) equals the true maximum.

### 2. Bulk Cargo Loader - slide 34
A 1,000 kg truck and six bulk cargos (grain, powder, liquid). Cargo is loaded by **EGP per kg**; the last one is loaded only partly.
Uses exact `Fraction` arithmetic, so the total is exactly 39800/7 = **5,685.71 EGP** with the truck exactly full.

### 3. DNA Sequence Compressor - slide 49
Builds a Huffman code for the four bases, packs the bits into **real bytes**, and decompresses them back to prove nothing is lost.
Sample (1,000 bases): 8,000 bits as text -> 1,813 bits with Huffman = 227 bytes, **77.3% saved** (9.4% better than a fixed 2-bit code).

### 4. Server Log Merger - slide 63
Five servers with sorted logs of different sizes. A min-heap decides the merge order, and the logs are **really merged** into one
time-sorted log. Optimal plan copies 77 lines against 100 for the naive order (23 saved).

### 5. Wi-Fi Mesh Planner - slide 101
Eight access points in a mall, twelve possible cable runs. Prim grows one network from the server room and prints every step.
Result: **111 m** instead of 291 m, cross-checked against Kruskal.

### 6. Cairo Metro Route Finder - slide 102
Cairo metro Lines 1 and 2 with their interchanges. Each station on each line is a graph node, riding costs 2 min per stop and changing line
costs 4 min. Example: Maadi -> Giza = Line 1 to Sadat, change, Line 2 to Giza = **32 min, 14 stops**.
*Travel and interchange times are simple estimates for the assignment, not the official timetable.*

## Project structure

```
greedy-algorithms-tasks-2/
├── README.md
├── run_all.py
├── 01-lab-device-reservation/main.py
├── 02-bulk-cargo-loader/main.py
├── 03-dna-sequence-compressor/main.py
├── 04-server-log-merger/main.py
├── 05-wifi-mesh-planner/main.py
└── 06-cairo-metro-route-finder/main.py
```
