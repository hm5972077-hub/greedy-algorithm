"""
Task 6 - Cairo Metro Route Finder      (Lecture slide 102)
Algorithm : Dijkstra's shortest path (greedy)
Greedy rule: always settle the CLOSEST unsettled station, then improve its neighbours.
             All weights are >= 0, so Dijkstra is correct.

Input : stations, travel times (and an interchange penalty), start, destination
Output: best route, with the interchanges, by TIME or by NUMBER OF STATIONS
Cost  : O((V + E) log V)

Model : every station on every line is a node (e.g. "Sadat@L1" and "Sadat@L2").
        Moving to the next station costs RIDE_MIN minutes.
        Changing line at a station costs TRANSFER_MIN minutes.
        (The times are simple estimates for the assignment, not the official timetable.)

Usage : python main.py                      -> demo routes
        python main.py Maadi Giza           -> fastest route
        python main.py Maadi Giza --stops   -> fewest stations
"""
import heapq
import sys

RIDE_MIN = 2        # minutes between two neighbouring stations (estimate)
TRANSFER_MIN = 4    # minutes to change lines (estimate)

LINE_1 = ["Helwan", "Ain Helwan", "Helwan University", "Wadi Hof", "Hadayek Helwan", "El-Maasara",
          "Tora El-Asmant", "Kozzika", "Tora El-Balad", "Sakanat El-Maadi", "Maadi", "Hadayek El-Maadi",
          "Dar El-Salam", "El-Zahraa", "Mar Girgis", "El-Malek El-Saleh", "Al-Sayeda Zeinab",
          "Saad Zaghloul", "Sadat", "Nasser", "Orabi", "Al-Shohadaa", "Ghamra", "El-Demerdash",
          "Manshiet El-Sadr", "Kobri El-Qobba", "Hammamat El-Qobba", "Saray El-Qobba",
          "Hadayeq El-Zaitoun", "Helmeyet El-Zaitoun", "El-Matareyya", "Ain Shams", "Ezbet El-Nakhl",
          "El-Marg", "New El-Marg"]

LINE_2 = ["Shubra El-Kheima", "Koliet El-Zeraa", "Mezallat", "Khalafawy", "St. Teresa", "Rod El-Farag",
          "Massara", "Al-Shohadaa", "Attaba", "Mohamed Naguib", "Sadat", "Opera", "Dokki", "El-Bohoth",
          "Cairo University", "Faisal", "Giza", "Omm El-Misryeen", "Sakiat Mekki", "El-Mounib"]

LINES = {"L1": LINE_1, "L2": LINE_2}


def build_graph(stop_cost):
    """Nodes are (station, line). 'stop_cost' = weight of one ride/transfer step."""
    graph, stations = {}, {}
    ride, transfer = (RIDE_MIN, TRANSFER_MIN) if stop_cost == "time" else (1, 0)
    for line, names in LINES.items():
        for name in names:
            stations.setdefault(name.lower(), name)
            graph.setdefault((name, line), [])
        for a, b in zip(names, names[1:]):
            graph[(a, line)].append(((b, line), ride))
            graph[(b, line)].append(((a, line), ride))
    for name in {n for n in LINE_1} & {n for n in LINE_2}:        # interchange stations
        graph[(name, "L1")].append(((name, "L2"), transfer))
        graph[(name, "L2")].append(((name, "L1"), transfer))
    return graph, stations


def dijkstra(graph, sources):
    dist = {n: float("inf") for n in graph}
    parent = {}
    heap = []
    for s in sources:
        dist[s] = 0
        parent[s] = None
        heap.append((0, s))
    heapq.heapify(heap)
    while heap:
        d, u = heapq.heappop(heap)                 # closest unsettled node
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, parent


def find_route(start, goal, mode="time"):
    graph, names = build_graph(mode)
    s, g = names.get(start.lower()), names.get(goal.lower())
    if not s or not g:
        bad = start if not s else goal
        sys.exit(f"Unknown station: {bad!r}")
    sources = [n for n in graph if n[0] == s]
    dist, parent = dijkstra(graph, sources)
    end = min((n for n in graph if n[0] == g), key=lambda n: dist[n])
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = parent[node]
    return dist[end], path[::-1]


def describe(cost, path, mode):
    legs, i = [], 0
    while i < len(path):
        j = i
        while j + 1 < len(path) and path[j + 1][1] == path[i][1] and path[j + 1][0] != path[j][0]:
            j += 1
        if j > i:
            legs.append((path[i][1], path[i][0], path[j][0], j - i))
        i = j + 1
    for k, (line, a, b, n) in enumerate(legs, 1):
        print(f"  {k}. Line {line[1]}: {a} -> {b}  ({n} stops)")
    changes = len(legs) - 1
    stops = sum(n for *_, n in legs)
    if mode == "time":
        print(f"  Total: {cost} min  |  {stops} stops, {changes} interchange(s)")
    else:
        print(f"  Total: {stops} stops, {changes} interchange(s)")
    return stops, changes


def main():
    args = [a for a in sys.argv[1:] if a != "--stops"]
    mode = "stops" if "--stops" in sys.argv else "time"
    print("=== Task 6: Cairo Metro Route Finder (Dijkstra) ===\n")

    if len(args) >= 2:
        trips = [(args[0], args[1])]
    else:
        trips = [("Maadi", "Giza"), ("Helwan", "New El-Marg"), ("Shubra El-Kheima", "Al-Sayeda Zeinab")]

    for a, b in trips:
        cost, path = find_route(a, b, mode)
        print(f"{a} -> {b}   [{'fastest' if mode == 'time' else 'fewest stations'}]")
        describe(cost, path, mode)
        print()

    if len(args) < 2:       # self-checks on the demo trips
        c, p = find_route("Maadi", "Giza")
        # Maadi -> Sadat = 8 stops on Line 1, one interchange, Sadat -> Giza = 6 stops on Line 2
        assert c == 8 * RIDE_MIN + TRANSFER_MIN + 6 * RIDE_MIN
        c, p = find_route("Helwan", "New El-Marg")
        assert c == (len(LINE_1) - 1) * RIDE_MIN and all(n[1] == "L1" for n in p)
        print("Self-check passed: Maadi->Giza = 32 min (1 interchange), Helwan->New El-Marg stays on Line 1.")


if __name__ == "__main__":
    main()
