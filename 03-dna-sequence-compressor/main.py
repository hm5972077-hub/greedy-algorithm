"""
Task 3 - DNA Sequence Compressor       (Lecture slide 49)
Algorithm : Huffman coding (greedy)
Greedy rule: merge the TWO least frequent symbols; frequent bases get short codes.

Input : a DNA string made of A, C, G, T   (default: a generated 1000-base sample)
Output: code table, real compressed BYTES, and the bits saved (%)
Cost  : O(n log n)

Usage : python main.py                 -> built-in sample
        python main.py ACGTTGCAAA...   -> your own sequence
        python main.py --file dna.txt  -> read the sequence from a file
"""
import heapq
import random
import sys
from collections import Counter
from itertools import count


def sample_dna(n=1000, seed=2026):
    """A realistic-looking sample where some bases are more common than others."""
    rng = random.Random(seed)
    return "".join(rng.choices("ATGC", weights=[45, 28, 17, 10], k=n))


def huffman_codes(text):
    freq = Counter(text)
    tie = count()
    heap = [(f, next(tie), (sym,)) for sym, f in freq.items()]
    heapq.heapify(heap)
    codes = {sym: "" for sym in freq}
    if len(heap) == 1:
        return freq, {next(iter(freq)): "0"}
    while len(heap) > 1:
        f1, _, g1 = heapq.heappop(heap)       # two least frequent groups
        f2, _, g2 = heapq.heappop(heap)
        for s in g1:
            codes[s] = "0" + codes[s]
        for s in g2:
            codes[s] = "1" + codes[s]
        heapq.heappush(heap, (f1 + f2, next(tie), g1 + g2))
    return freq, codes


def to_bytes(bits):
    pad = (-len(bits)) % 8
    bits += "0" * pad
    data = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))
    return data, pad


def from_bytes(data, pad, codes, n):
    bits = "".join(f"{b:08b}" for b in data)
    bits = bits[:len(bits) - pad] if pad else bits
    rev, out, cur = {v: k for k, v in codes.items()}, [], ""
    for bit in bits:
        cur += bit
        if cur in rev:
            out.append(rev[cur])
            cur = ""
    return "".join(out)


def read_input():
    args = sys.argv[1:]
    if args[:1] == ["--file"] and len(args) > 1:
        text = open(args[1]).read()
    elif args:
        text = "".join(args)
    else:
        return sample_dna()
    text = "".join(ch for ch in text.upper() if ch in "ACGT")
    if not text:
        sys.exit("Please give a sequence made of A, C, G, T.")
    return text


def main():
    dna = read_input()
    print("=== Task 3: DNA Sequence Compressor (Huffman) ===\n")
    print(f"Sequence length: {len(dna)} bases")
    print(f"Preview        : {dna[:60]}{'...' if len(dna) > 60 else ''}\n")

    freq, codes = huffman_codes(dna)
    print(f"{'Base':<6}{'Count':>7}{'Share':>8}  Code")
    for sym in sorted(codes, key=lambda s: (len(codes[s]), codes[s])):
        print(f"{sym:<6}{freq[sym]:>7}{100 * freq[sym] / len(dna):>7.1f}%  {codes[sym]}")

    bits = "".join(codes[c] for c in dna)
    packed, pad = to_bytes(bits)

    ascii_bits = len(dna) * 8          # 1 byte per letter in a normal text file
    fixed_bits = len(dna) * 2          # best fixed-length code for 4 letters
    print(f"\nAs text (8 bits/base) : {ascii_bits:>7} bits")
    print(f"Fixed 2 bits/base     : {fixed_bits:>7} bits")
    print(f"Huffman               : {len(bits):>7} bits  ({len(bits) / len(dna):.3f} bits/base)")
    print(f"Real compressed bytes : {len(packed):>7} bytes (+{pad} padding bits)")
    print(f"\nSaved vs text   : {100 * (1 - len(bits) / ascii_bits):.1f}%")
    print(f"Saved vs 2-bit  : {100 * (1 - len(bits) / fixed_bits):.1f}%")

    assert from_bytes(packed, pad, codes, len(dna)) == dna
    print("\nSelf-check passed: decompressing the bytes gives the exact DNA back.")


if __name__ == "__main__":
    main()
