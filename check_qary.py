"""Exact checks of the occupancy reduction and the ternary transition."""
from fractions import Fraction
from itertools import product


def partitions(total, entries, limit):
    if entries == 1:
        if total <= limit:
            yield (total,)
        return
    for first in range(min(total, limit), -1, -1):
        for rest in partitions(total-first, entries-1, first):
            yield (first,) + rest


def canonical(m, q):
    for high in range((m+q-1)//q, m+1):
        low, extra = divmod(m-high, q-1)
        yield (high,) + (low+1,)*extra + (low,)*(q-1-extra)


def log_upper_hull(parts, m, q, tilt):
    # exp(lambda/m)=tilt. The common denominator tilt.denominator**m cancels.
    powers = [tilt.numerator**i * tilt.denominator**(m-i) for i in range(m+1)]
    points = {}
    for p in parts:
        sq = sum(x*x for x in p)
        score = sum(powers[x] for x in p)
        points[sq] = max(points.get(sq, 0), score)
    hull = []
    for u, v in sorted(points.items()):
        while len(hull) >= 2:
            x, a = hull[-2]
            y, b = hull[-1]
            if v**(y-x) * a**(u-y) < b**(u-x):
                break
            hull.pop()
        hull.append((u, v))
    return hull


def main():
    checked = 0
    for m, q in product(range(2, 18), range(2, 8)):
        parts = list(partitions(m, q, m))
        reduced = list(canonical(m, q))
        for tilt in map(Fraction, ["21/20", "3/2", "3", "5", "11"]):
            full = log_upper_hull(parts, m, q, tilt)
            small = log_upper_hull(reduced, m, q, tilt)
            assert full == small, (m, q, tilt)
            checked += 1
    print("exact full vs. canonical hulls:", checked)
    for z in [2, 3, 4, 5, 6, 7]:
        full = log_upper_hull(list(canonical(3, 3)), 3, 3, Fraction(z))
        is_middle_exposed = any(v == 5 for v, score in full)
        assert is_middle_exposed == (z >= 5)
    print("ternary transition (small integer tilts): 6/6")


if __name__ == "__main__":
    main()
