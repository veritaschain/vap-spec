"""Which key intervals can be judged from time bounds alone? Exhaustive check on small integers.

start <= t < end is the authorised interval. seen (U) is an independent upper bound on signing.
low (L) is an independent lower bound, or None. The true signing time s is any integer in [L, U].
"""
from itertools import product

N = 9
YES, NO, UNKNOWN = "yes", "no", "unresolved"


def governs_signing(start, end, low, seen):
    if seen < start or (low is not None and low >= end):
        return NO
    return YES if low is not None and low >= start and seen < end else UNKNOWN


def governs_acceptance(start, end, low, seen):
    if seen < start or (low is not None and low >= end):
        return NO
    return YES if seen < end else UNKNOWN


def undeclared(*a):
    x, y = governs_signing(*a), governs_acceptance(*a)
    return x if x == y else UNKNOWN


total = differ = admits_early = 0
regions = set()
for start, end, seen, low in product(range(1, N), range(1, N + 1), range(N), [None, *range(N)]):
    if start >= end or (low is not None and low > seen):
        continue
    total += 1
    a = (start, end, low, seen)
    possible = {start <= s < end for s in range(low if low is not None else 0, seen + 1)}
    truth = YES if possible == {True} else NO if possible == {False} else UNKNOWN
    assert governs_signing(*a) == truth, a                       # sound and complete for signing time
    x, y = governs_signing(*a), governs_acceptance(*a)
    if x != y:
        differ += 1
        assert (x, y) == (UNKNOWN, YES), a
        regions.add((start <= seen < end, low is None or low < start))
        admits_early += False in possible
print("situations", total)
print("readings differ in", differ, "- always unresolved against yes, always with start <= seen < end and no lower bound >= start:", regions == {(True, True)})
print("of those, signing before the start remains possible in", admits_early)
named = {"KH-05 no start": (0, 1800, None, 1000), "KH-06 seen after end": (0, 1800, None, 1900),
         "KH-07 seen before start": (1200, 1800, None, 1000), "KH-10 start inside bound": (900, 1800, None, 1000),
         "KH-10 plus lower bound 950": (900, 1800, 950, 1000)}
for n, a in named.items():
    if a[0] == 0:
        a = (0, a[1], 0, a[3])       # no start limit: nothing precedes it
    print(f"{n:28s} signing={governs_signing(*a):10s} acceptance={governs_acceptance(*a):10s} undeclared={undeclared(*a)}")
