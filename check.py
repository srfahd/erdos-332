"""Finite stress tests for proof.md. Python 3.10+ and standard library only."""
from collections import Counter
from itertools import combinations, product
from math import isqrt


def counts(points):
    return Counter(y - x for x, y in combinations(points, 2))


def subsets(n):
    for mask in range(1 << n):
        yield tuple(i + 1 for i in range(n) if (mask >> i) & 1)


def check_deficits():
    cases = 0
    tests = [(f, counts(f)) for f in subsets(8)]
    for a in subsets(9):
        r = counts(a)
        for f, rf in tests:
            sums = Counter(x + y for x in a for y in f)
            loss = len(f) * len(a) - len(sums)
            collisions = sum(n * (n - 1) // 2 for n in sums.values())
            assert collisions == sum(n * r[d] for d, n in rf.items())
            assert loss <= collisions and 2 * collisions <= len(f) * loss
            cases += 1
    print("Deficit identities:", cases)


# C = [1,8] union [4^k, 4^k + 4^(k-1)] for k >= 2.
def allowed(d):
    if d <= 8:
        return d >= 1
    p = 1 << (2 * ((d.bit_length() - 1) // 2))
    return p >= 16 and d <= p + p // 4


def window(lower, width):
    p = 16
    while p <= lower or p // 4 < width:
        p *= 4
    return p


def growth(x):
    return 3 * x + 1 if x % 2 else x // 2


def extend(points, d=None, bound=0):
    m = points[-1] if points else 0
    z = window(max([bound, m, d or 0] + [growth(x) for x in points[-2:]]),
               m + (d or 0))
    t = z + m
    old = len(points)
    points.append(t)
    if d is not None:
        points.append(t + d)
    for i in range(max(old, 2), len(points)):
        assert points[i] > growth(points[i - 2])


def support():
    yield from range(1, 9)
    p = 16
    while True:
        yield from range(p, p + p // 4 + 1)
        p *= 4


def check_packing(seed=(), mode="sidon", stages=10):
    b = list(seed)
    assert len(counts(b)) == len(b) * (len(b) - 1) // 2
    if len(b) % 2:
        extend(b)
    fixed = len(b) // 2
    visits = Counter()
    for k in range(1, stages + 1):
        before = counts(b)
        if mode == "sidon":
            d = next(h for h in support() if not before[h])
            append = True
        else:
            d = 1 + ((k - 1) % 3)
            visits[d] += 1
            if mode == "profile":
                append = before[d] < 2 + d % 3
            else:
                append = d == 1 or not before[d]
        if append:
            extend(b, d)
        start = window(b[-1], k - 1)
        for d in range(start, start + k):
            extend(b, d, start + k - 1)
        r = counts(b)
        assert all(allowed(h) for h in r)
        if mode == "sidon":
            assert max(r.values()) == 1
            it = support()
            assert all(next(it) in r for _ in range(k))
        elif mode == "profile":
            assert all(n <= 2 + h % 3 for h, n in r.items())
            assert all(r[h] >= min(v, 2 + h % 3) for h, v in visits.items())
        else:
            assert r[1] >= visits[1]
            assert all(n <= 2 for h, n in r.items() if h != 1)
        gaps = [y - x for x, y in zip(b[::2], b[1::2])]
        assert sum(y != x + 1 for x, y in zip(gaps, gaps[1:])) <= 2 * k + fixed
    if mode == "recurrent":
        assert any(n == 2 for h, n in r.items() if h != 1)
    return len(b)


def check_seeds():
    seeds = [f for f in subsets(8) if max(counts(f).values(), default=0) <= 1]
    for f in seeds:
        check_packing(f)
    print("Sidon seeds / stages:", len(seeds), "/", 10)
    for mode in ("profile", "recurrent"):
        print("Multiplicity test:", mode, check_packing(mode=mode, stages=16), "points")



def check_weights():
    cases = 0
    for weights in product(range(1, 7), repeat=5):
        points, k = {0}, 0
        for w in weights:
            k = max(k, w - 2 * max(points))
            points |= {x + w for x in points}
        positive = [0] + sorted(counts(sorted(points)))
        assert all(y - x <= k for x, y in zip(positive, positive[1:]))
        cases += 1
    print("Weight vectors (including repeated weights):", cases)


def check_ternary():
    blocks = [(1, 4), (5, 9)]
    n = 10
    retained = []
    for digits in product(range(2), repeat=n):
        if not any(all(digits[l:r]) for l, r in blocks):
            retained.append(sum(x * 3**i for i, x in enumerate(digits)))
    assert len(retained) == (2**3 - 1) * (2**4 - 1) * 2**(n - 7)
    r = counts(sorted(retained))
    lengths = []
    for l, end in blocks:
        center = sum(3**j for j in range(l, end))
        radius = (3**l - 1) // 2
        interval = range(center - radius, center + radius + 1)
        assert not any(d in r for d in interval)
        lengths.append(len(interval))
    print("Ternary retention / missing interval lengths:", len(retained), "/", 2**n, lengths)


def check_budget():
    # h(N) = floor(sqrt(N)). For h(N) <= d, N <= (d+1)^2 - 1.
    starts = {}
    last = 0
    for d in range(1, 101):
        starts[d] = max(last + d, (d + 1)**2 - 1)
        last = starts[d] + d
    for n in range(1, 101):
        bad = 0
        for b, c in combinations(range(1, n + 1), 2):
            if starts[c-b] < b:  # no forward translation to the designated pair
                assert c-b < isqrt(n)
                bad += 1
        assert bad <= n * isqrt(n)
    print("Forward-shift budget through N = 100: OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    check_deficits()
    check_seeds()
    check_weights()
    check_ternary()
    check_budget()
    print("All finite checks passed.")

