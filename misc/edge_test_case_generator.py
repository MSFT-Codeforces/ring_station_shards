
def case_to_str(n, T, p, f):
    assert len(p) == n and len(f) == n
    return f"{n} {T}\n" + " ".join(map(str, p)) + "\n" + " ".join(map(str, f))

cases = []

# 1) n=1, minimal T; can buy but cannot move (tests buy-before-move + termination)
cases.append((1, 1, [1], [2]))

# 2) n=1, large T but still cannot move; catches "buy multiple shards per visit" bug
cases.append((1, 100_000_000, [1], [100_000_001]))

# 3) n=1, cannot buy but can move once and later stop (looping on same index)
cases.append((1, 1, [2], [1]))

# 4) n=1, huge T, tiny fee -> enormous iterations if simulated
cases.append((1, 10**18, [10**9], [1]))

# 5) n=2, stop at bay 2 (wrap/indexing + last-bay purchase logic)
cases.append((2, 5, [3, 1], [2, 10]))

# 6) n=2, stop after wrap-around back at bay 1 (wrap + off-by-one)
cases.append((2, 6, [2, 100], [2, 2]))

# 7) all equal (simple baseline)
cases.append((5, 24, [5] * 5, [5] * 5))

# 8) increasing prices, constant small fees
cases.append((5, 10, [1, 2, 3, 4, 5], [1] * 5))

# 9) decreasing prices, constant small fees (can’t buy early, can buy later)
cases.append((5, 10, [5, 4, 3, 2, 1], [1] * 5))

# 10) alternating extreme prices/fees
cases.append((
    6,
    1_000_000_005,
    [1, 10**9, 1, 10**9, 1, 10**9],
    [10**9, 1, 10**9, 1, 10**9, 1]
))

# 11) one huge "gate" fee where expedition ends, but purchase at gate still counts
cases.append((8, 20, [1] * 8, [1, 1, 1, 1, 10**9, 1, 1, 1]))

# 12) sparse cheap bays among expensive ones (tests skipping + partial-lap logic)
cases.append((7, 20, [100, 100, 1, 100, 1, 100, 1], [2] * 7))

# 13) maximum n stress: huge T, tiny fees (kills per-move simulation)
n13 = 200_000
cases.append((n13, 10**18, [10**9] * n13, [1] * n13))

# 14) medium-large with huge values + alternating fees (64-bit sum / pattern stress)
n14 = 2000
p14 = [10**9] * (n14 - 1) + [1]
f14 = [10**9 if (i % 2 == 0) else 1 for i in range(n14)]
cases.append((n14, 10**18, p14, f14))

# 15) cannot buy at start but can move; later buys happen; ends at last fee
cases.append((3, 3, [5, 1, 1], [1, 1, 5]))

assert len(cases) == 15

print("Test Cases:")
for i, (n, T, p, f) in enumerate(cases, start=1):
    print(f"Input {i}:")
    print(case_to_str(n, T, p, f))
    if i != len(cases):
        print()
