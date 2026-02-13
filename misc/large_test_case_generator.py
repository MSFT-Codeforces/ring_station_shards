
import sys
import random

def write_line_numbers(out, iterable, n):
    it = iter(iterable)
    first = next(it)  # n >= 1 by constraints
    out.write(str(first))
    cnt = 1
    for x in it:
        out.write(' ')
        out.write(str(x))
        cnt += 1
    out.write('\n')
    assert cnt == n

def gen_const(val, n):
    for _ in range(n):
        yield val

def case1(n=200_000, T=10**18):
    # Max-iterations stress: all costs minimal
    p = gen_const(1, n)
    f = gen_const(1, n)
    return n, T, p, f

def case2(n=200_000, T=10**18):
    # Many moves, almost never buy: expensive shards, cheap travel
    p = gen_const(10**9, n)
    f = gen_const(1, n)
    return n, T, p, f

def case3(n=200_000):
    # Buy at bay 1 then immediately cannot move (tests action order + last purchase)
    T = 999_999_999
    def p():
        yield 1
        for _ in range(n - 1):
            yield 10**9
    def f():
        yield 10**9
        for _ in range(n - 1):
            yield 1
    return n, T, p(), f()

def case4(n=200_000, T=10**18):
    # Alternating extremes (p and f)
    def p():
        for i in range(1, n + 1):
            yield 1 if (i % 2 == 1) else 10**9
    def f():
        for i in range(1, n + 1):
            yield 10**9 if (i % 2 == 1) else 1
    return n, T, p(), f()

def case5(n=200_000, T=10**18):
    # Increasing prices around the ring
    def p():
        for i in range(1, n + 1):
            yield i
    f = gen_const(1, n)
    return n, T, p(), f

def case6(n=200_000, T=10**18 - 12345):
    # Decreasing prices around the ring
    def p():
        for i in range(1, n + 1):
            yield n - i + 1
    f = gen_const(2, n)
    return n, T, p(), f

def case7(n=200_000, k=150_000):
    # Single "gate": end at bay k after buying there (can't pay f_k)
    f_k = 500_000_000
    T = (k - 1) + f_k  # reach k with exactly f_k credits (no buys before k)
    def p():
        for i in range(1, n + 1):
            yield 1 if i == k else 10**9
    def f():
        for i in range(1, n + 1):
            yield f_k if i == k else 1
    return n, T, p(), f()

def case8(n=200_000):
    # Termination at bay n after buying there (wrap-around/indexing sensitive)
    f_n = 300_000_000
    T = (n - 1) + f_n  # reach n with exactly f_n credits (no buys before n)
    def p():
        for i in range(1, n + 1):
            yield 1 if i == n else 10**9
    def f():
        for i in range(1, n + 1):
            yield f_n if i == n else 1
    return n, T, p(), f()

def case9(n=200_000, T=10**18, seed=123):
    # Large random-like case (reproducible)
    rng = random.Random(seed)
    def p():
        for _ in range(n):
            yield rng.randint(1, 10**9)
    def f():
        for _ in range(n):
            yield rng.randint(1, 10**9)
    return n, T, p(), f()

def case10(n=200_000, T=10**18):
    # Phase-change behavior: many distinct prices, constant small fee
    def p():
        for i in range(1, n + 1):
            yield 1 + (i % 1000) * 1_000_000  # in [1, 999,000,001]
    f = gen_const(1, n)
    return n, T, p(), f

cases = [case1, case2, case3, case4, case5, case6, case7, case8, case9, case10]

out = sys.stdout
out.write("Test Cases:\n")
for idx, make_case in enumerate(cases, start=1):
    n, T, p_iter, f_iter = make_case()
    out.write(f"Input {idx}:\n")
    out.write(f"{n} {T}\n")
    write_line_numbers(out, p_iter, n)
    write_line_numbers(out, f_iter, n)
    if idx != len(cases):
        out.write("\n")
