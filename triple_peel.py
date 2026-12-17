"""Deterministic closure schedules for three-way dependency networks."""
from itertools import combinations


def _input(size, triples):
    if type(size) is not int or size < 0:
        raise ValueError("size must be a nonnegative integer")
    edges = set()
    for row in triples:
        row = tuple(row)
        if (len(row) != 3 or any(type(x) is not int or not 0 <= x < size for x in row)
                or len(set(row)) != 3):
            raise ValueError("each triple needs three distinct in-range integer labels")
        edges.add(tuple(sorted(row)))
    return edges


def plan(size, triples):
    """Return a four-node seed and a tuple of activating triples, or None.

    All four triples within the seed must exist. Each later triple must add
    exactly one new vertex. The first viable seed wins in lexicographic order.
    """
    edges = _input(size, triples)
    ordered = sorted(edges)
    for seed in combinations(range(size), 4):
        if not all(e in edges for e in combinations(seed, 3)):
            continue
        live = set(seed)
        steps = []
        while len(live) < size:
            for row in ordered:
                missing = set(row) - live
                if len(missing) == 1:
                    steps.append(row)
                    live.update(missing)
                    break
            else:
                break
        if len(live) == size:
            return seed, tuple(steps)
    return None


def verify(size, triples, schedule):
    """Check a proposed schedule; malformed networks raise ValueError."""
    edges = _input(size, triples)
    if not isinstance(schedule, (list, tuple)) or len(schedule) != 2:
        return False
    seed, steps = schedule
    if not isinstance(seed, (list, tuple)) or not isinstance(steps, (list, tuple)):
        return False
    if (len(seed) != 4 or any(type(i) is not int or not 0 <= i < size for i in seed)
            or len(set(seed)) != 4 or len(steps) != size - 4):
        return False
    if not all(e in edges for e in combinations(sorted(seed), 3)):
        return False
    live = set(seed)
    for row in steps:
        if not isinstance(row, (tuple, list)) or len(row) != 3:
            return False
        if any(type(x) is not int for x in row) or tuple(sorted(row)) not in edges:
            return False
        if len(set(row) - live) != 1:
            return False
        live.update(row)
    return len(live) == size
