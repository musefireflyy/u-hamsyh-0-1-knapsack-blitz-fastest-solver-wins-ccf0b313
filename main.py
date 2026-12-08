"""0/1 Knapsack Blitz — fast exact solver (Python 3.13, stdlib only).

Reads one batch from /input/<id>.in, writes one answer per case to
/output/<id>.out.  Every case is guaranteed to meet one of four bounds,
and the solver picks the cheapest exact method per case:

  (4) every usable item fits            -> sum of values
  (1) n * W <= 2,000,000                -> DP over capacities
  (2) n * total value <= 2,000,000      -> DP over values
  (3) n <= 30                           -> meet in the middle
  (fallback, should never trigger)      -> Pareto-frontier DP

Items heavier than the capacity, and items of value 0, never change the
answer and are dropped before solving.
"""

import os


def dp_capacity(W, items):
    """Max value with capacity W; items is a list of (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        lim = W + 1 - w
        shifted = [x + v for x in dp[:lim]]
        tail = dp[w:]
        dp[w:] = [a if a >= b else b for a, b in zip(tail, shifted)]
    return dp[W]


def dp_value(W, items, total_v):
    """Max value with capacity W via min-weight-for-value DP."""
    big = 1 << 62
    dp = [big] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        lim = total_v + 1 - v
        shifted = [x + w for x in dp[:lim]]
        tail = dp[v:]
        dp[v:] = [a if a <= b else b for a, b in zip(tail, shifted)]
    for x in range(total_v, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def _enum_subsets(part, W):
    """All (weight, value) subset sums of part, pruned to the Pareto front."""
    res = [(0, 0)]
    for w, v in part:
        res = res + [(sw + w, sv + v) for sw, sv in res]
    res.sort()
    pruned = []
    best = -1
    for sw, sv in res:
        if sw > W:
            continue
        if sv > best:
            pruned.append((sw, sv))
            best = sv
    return pruned


def mitm(W, items):
    """Meet in the middle for n <= 30."""
    import bisect

    half = len(items) // 2
    left = _enum_subsets(items[:half], W)
    right = _enum_subsets(items[half:], W)
    rweights = [p[0] for p in right]
    rvalues = [p[1] for p in right]
    best = 0
    for lw, lv in left:
        i = bisect.bisect_right(rweights, W - lw) - 1
        if i >= 0:
            tot = lv + rvalues[i]
            if tot > best:
                best = tot
    return best


def frontier(W, items):
    """Pareto-frontier DP; safety fallback, always exact."""
    front = [(0, 0)]
    for w, v in items:
        # new pairs keep front's weight order, so merge linearly (no sort)
        new = []
        for sw, sv in front:
            nw = sw + w
            if nw <= W:
                new.append((nw, sv + v))
        merged = []
        i = j = 0
        lf, ln = len(front), len(new)
        best = -1
        while i < lf or j < ln:
            if j >= ln or (i < lf and front[i][0] <= new[j][0]):
                sw, sv = front[i]
                i += 1
            else:
                sw, sv = new[j]
                j += 1
            if sv > best:
                merged.append((sw, sv))
                best = sv
        front = merged
    return front[-1][1] if front else 0


def solve_case(W, items):
    # Dispatch note: the four bounds are checked cheapest-first; a case
    # that meets none of them (the rules guarantee this never happens)
    # falls through to the exact Pareto-frontier fallback below.
    usable = []
    total_w = 0
    total_v = 0
    for w, v in items:
        if v and w <= W:
            usable.append((w, v))
            total_w += w
            total_v += v
    n = len(usable)
    if n == 0:
        return 0
    if total_w <= W:
        return total_v
    cap_cost = n * W
    val_cost = n * total_v
    cap_ok = cap_cost <= 2000000
    val_ok = val_cost <= 2000000
    if cap_ok and (not val_ok or cap_cost <= val_cost):
        return dp_capacity(W, usable)
    if val_ok:
        return dp_value(W, usable, total_v)
    if n <= 30:
        return mitm(W, usable)
    return frontier(W, usable)


def main():
    in_dir = os.environ.get("KNAPSACK_INPUT_DIR", "/input")
    out_dir = os.environ.get("KNAPSACK_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    T = nums[0]
    pos = 1
    out_lines = []
    for _ in range(T):
        N = nums[pos]
        W = nums[pos + 1]
        pos += 2
        ws = nums[pos:pos + 2 * N:2]
        vs = nums[pos + 1:pos + 2 * N:2]
        pos += 2 * N
        out_lines.append(str(solve_case(W, list(zip(ws, vs)))))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out_lines))
        f.write("\n")


if __name__ == "__main__":
    main()
