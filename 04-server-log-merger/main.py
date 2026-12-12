"""
Task 4 - Server Log Merger             (Lecture slide 63)
Algorithm : Optimal Merge Patterns (greedy)
Greedy rule: always merge the TWO SMALLEST logs first, so big logs get copied
             as few times as possible.

Input : sorted log files from several servers (each line has a timestamp)
Output: one log file sorted by time + the merge plan and its copy cost
Cost  : O(n log n) to plan the order (min-heap)

Extra : compares the optimal plan with the naive "merge in the order given" plan.
"""
import heapq
import random
from itertools import count

SERVERS = {"web-1": 4, "web-2": 12, "db-1": 7, "cache": 3, "auth": 9}   # server -> number of log lines
MESSAGES = ["GET /home 200", "POST /login 200", "query ok", "slow query 1.2s",
            "cache hit", "cache miss", "token refreshed", "timeout 504", "disk 81% used"]


def make_logs(seed=11):
    """Each server's log is already sorted by time (HH:MM:SS)."""
    rng = random.Random(seed)
    logs = {}
    for server, n in SERVERS.items():
        secs = sorted(rng.sample(range(8 * 3600, 18 * 3600), n))
        logs[server] = [(s, server, rng.choice(MESSAGES)) for s in secs]
    return logs


def stamp(sec):
    return f"{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def merge_two(a, b):
    """Classic merge of two sorted lists."""
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i][0] <= b[j][0]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]


def optimal_merge(logs):
    tie = count()
    heap = [(len(lines), next(tie), name, lines) for name, lines in logs.items()]
    heapq.heapify(heap)
    steps, cost = [], 0
    while len(heap) > 1:
        n1, _, name1, l1 = heapq.heappop(heap)       # smallest
        n2, _, name2, l2 = heapq.heappop(heap)       # second smallest
        merged = merge_two(l1, l2)
        cost += len(merged)                          # lines copied in this merge
        steps.append((name1, n1, name2, n2, len(merged)))
        heapq.heappush(heap, (len(merged), next(tie), f"({name1}+{name2})", merged))
    return heap[0][3], steps, cost


def naive_cost(sizes):
    """Merge in the given order: ((s1+s2)+s3)+s4 ..."""
    cost, running = 0, sizes[0]
    for s in sizes[1:]:
        running += s
        cost += running
    return cost


def main():
    print("=== Task 4: Server Log Merger (Optimal Merge Patterns) ===\n")
    logs = make_logs()
    print("Input logs (already sorted by time):")
    for name, lines in logs.items():
        print(f"  {name:<6} {len(lines):>3} lines   {stamp(lines[0][0])} -> {stamp(lines[-1][0])}")

    merged, steps, cost = optimal_merge(logs)

    print("\nMerge plan (two smallest first):")
    for i, (n1, s1, n2, s2, out) in enumerate(steps, 1):
        print(f"  Step {i}: {n1} ({s1}) + {n2} ({s2}) -> {out} lines   cost {out}")

    naive = naive_cost(list(len(l) for l in logs.values()))
    print(f"\nOptimal copy cost : {cost}")
    print(f"Naive order cost  : {naive}   (merging in the order given)")
    print(f"Saved             : {naive - cost} line copies")

    print("\nFirst 10 lines of the merged log:")
    for sec, server, msg in merged[:10]:
        print(f"  {stamp(sec)}  {server:<6} {msg}")

    assert len(merged) == sum(SERVERS.values())
    assert all(a[0] <= b[0] for a, b in zip(merged, merged[1:]))
    assert cost <= naive
    print(f"\nSelf-check passed: {len(merged)} lines, sorted by time, optimal cost <= naive.")


if __name__ == "__main__":
    main()
