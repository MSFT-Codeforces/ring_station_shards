
def format_case(n, T, p, f):
    assert len(p) == n and len(f) == n
    return f"{n} {T}\n" + " ".join(map(str, p)) + "\n" + " ".join(map(str, f))

cases = []

# 1) n=1, T minimal; buy possible but cannot move (buy-before-move + last purchase counts)
cases.append((1, 1, [1], [2]))

# 2) n=1; cannot buy, can pay one fee, then stop next iteration
cases.append((1, 1, [2], [1]))

# 3) n=1; multiple cycles, tests "one shard per visit" (revisits allow more buys)
cases.append((1, 5, [2], [1]))

# 4) n=2; purchase at start consumes all money, cannot move (counts that purchase)
cases.append((2, 3, [3, 1], [2, 2]))

# 5) n=2; can't buy at bay1 but can move, then buy at bay2, then can't pass large fee
cases.append((2, 3, [4, 1], [1, 5]))

# 6) all equal p and f; stable behavior around ring
cases.append((3, 10, [2, 2, 2], [1, 1, 1]))

# 7) increasing prices; buys early then stops buying as credits decrease
cases.append((4, 9, [1, 2, 3, 4], [1, 1, 1, 1]))

# 8) decreasing prices; may skip early expensive bays, buy later cheaper bays
cases.append((4, 9, [4, 3, 2, 1], [1, 1, 1, 1]))

# 9) alternating extremes in both prices and fees
cases.append((5, 12, [1, 10, 1, 10, 1], [2, 1, 2, 1, 2]))

# 10) one huge fee "gate" causing termination at a specific bay
cases.append((5, 15, [2, 2, 2, 2, 2], [1, 1, 20, 1, 1]))

# 11) one huge price outlier; tests correct skipping (can't buy there)
cases.append((6, 20, [2, 2, 100, 2, 2, 2], [1, 1, 1, 1, 1, 1]))

# 12) termination at bay n due to large f_n; still can buy at bay n before stopping
cases.append((6, 8, [1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 10]))

# 13) can't buy at early expensive bays, but can buy later cheap bays
cases.append((7, 9, [10, 10, 1, 1, 1, 10, 10], [1, 1, 1, 1, 1, 1, 1]))

# 14) increasing fees; tests cumulative fee burden and mid-run termination
cases.append((8, 25, [1, 1, 1, 1, 1, 1, 1, 1], [1, 2, 3, 4, 5, 6, 7, 8]))

# 15) larger (still small) n with mixed patterns, duplicates, and a gate; wrap-around exercised
cases.append((
    20, 50,
    [2, 5, 2, 5, 2, 5, 1, 1, 3, 3, 2, 2, 8, 1, 1, 4, 4, 2, 6, 2],
    [1, 1, 2, 2, 1, 1, 3, 3, 1, 1, 2, 2, 9, 1, 1, 4, 1, 2, 1, 7]
))

assert len(cases) == 15

print("Test Cases:")
for i, (n, T, p, f) in enumerate(cases, 1):
    print(f"Input {i}:")
    print(format_case(n, T, p, f))
    print()
