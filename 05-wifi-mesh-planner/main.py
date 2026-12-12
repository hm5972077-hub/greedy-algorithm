"""
Task 5 - Wi-Fi Mesh Planner            (Lecture slide 101)
Algorithm : Prim's Minimum Spanning Tree (greedy)
Greedy rule: grow ONE connected network; each step add the CHEAPEST cable that
             reaches a new access point (never creates a cycle).

Scenario : access points in a mall that must all be connected with the least cable.
Input    : access points + possible links with cable length (metres)
Output   : backbone links to install and the total cable
Cost     : O(E log V) with a min-heap

Extra    : the result is cross-checked against Kruskal (task 5 of set 1) - both
           must give the same total.
"""
import heapq

POINTS = ["Server Room", "Entrance", "Food Court", "Cinema", "Gym", "Parking", "Offices", "Roof"]

# (point1, point2, cable metres)
LINKS = [
    ("Server Room", "Offices",    12), ("Server Room", "Food Court", 25),
    ("Server Room", "Entrance",   30), ("Entrance",    "Food Court", 18),
    ("Entrance",    "Parking",    22), ("Food Court",  "Cinema",     20),
    ("Food Court",  "Offices",    15), ("Cinema",      "Gym",        14),
    ("Cinema",      "Roof",       28), ("Gym",         "Roof",       10),
    ("Parking",     "Gym",        40), ("Offices",     "Roof",       35),
]


def build_graph(links):
    g = {}
    for a, b, w in links:
        g.setdefault(a, []).append((w, b))
        g.setdefault(b, []).append((w, a))
    return g


def prim(graph, start):
    visited = {start}
    heap = [(w, start, v) for w, v in graph[start]]
    heapq.heapify(heap)
    chosen, total = [], 0
    while heap and len(visited) < len(graph):
        w, u, v = heapq.heappop(heap)             # cheapest cable leaving our network
        if v in visited:
            continue                              # would create a cycle -> skip
        visited.add(v)
        chosen.append((u, v, w))
        total += w
        print(f"  add {u:<12} -- {v:<12} {w:>3} m   (network: {len(visited)}/{len(graph)} points)")
        for w2, x in graph[v]:
            if x not in visited:
                heapq.heappush(heap, (w2, v, x))
    return chosen, total


def kruskal_total(points, links):
    parent = {p: p for p in points}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    for a, b, w in sorted(links, key=lambda e: e[2]):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            total += w
    return total


def main():
    print("=== Task 5: Wi-Fi Mesh Planner (Prim MST) ===\n")
    print(f"{len(POINTS)} access points, {len(LINKS)} possible links.")
    print("Growing the network from 'Server Room':\n")

    graph = build_graph(LINKS)
    chosen, total = prim(graph, "Server Room")

    print(f"\nBackbone links to install ({len(chosen)}):")
    for u, v, w in chosen:
        print(f"  {u} <-> {v}: {w} m")
    all_cable = sum(w for _, _, w in LINKS)
    print(f"\nTotal cable needed : {total} m")
    print(f"If we used all links: {all_cable} m  (saved {all_cable - total} m)")

    assert len(chosen) == len(POINTS) - 1
    assert total == kruskal_total(POINTS, LINKS)
    print("Self-check passed: N-1 links and the total matches Kruskal.")


if __name__ == "__main__":
    main()
