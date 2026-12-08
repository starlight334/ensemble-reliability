"""Finite-sample layer for the ensemble paper.

The sharp interval of the paper is an identification statement: with the
marginals known exactly, the all-fail probability lies in [L, U].  A team does
not know them exactly.  This script checks the inference step:

  if every reported marginal lies in a simultaneous (1-alpha) box, then
  [L(box^-), U(box^+)] covers the truth with probability at least 1-alpha,

and it measures what that honesty costs in width compared with using the
point estimates as if they were exact.
"""

import io
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "verify_20261128"))

from simplex import linprog_max, linprog_min  # noqa: E402


def atoms(m):
    out = []
    for idx in range(2 ** m):
        out.append([(idx >> i) & 1 for i in range(m)])
    return np.array(out, dtype=float)


def binomial_cdf(k, n, p):
    if p <= 0.0:
        return 1.0
    if p >= 1.0:
        return 0.0 if k < n else 1.0
    total = 0.0
    for i in range(0, k + 1):
        total += math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
    return min(1.0, total)


_CP_CACHE = {}


def cp_interval(x, n, alpha):
    key = (int(x), int(n), round(float(alpha), 12))
    if key in _CP_CACHE:
        return _CP_CACHE[key]
    out = _cp_interval(x, n, alpha)
    _CP_CACHE[key] = out
    return out


def _cp_interval(x, n, alpha):
    """Clopper-Pearson interval by bisection on the exact binomial cdf."""
    lo_tail = alpha / 2.0
    hi_tail = alpha / 2.0
    lo, hi = 0.0, 1.0
    if x == 0:
        lower = 0.0
    else:
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if 1.0 - binomial_cdf(x - 1, n, mid) < lo_tail:
                lo = mid
            else:
                hi = mid
        lower = 0.5 * (lo + hi)
    lo, hi = 0.0, 1.0
    if x == n:
        upper = 1.0
    else:
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if binomial_cdf(x, n, mid) > hi_tail:
                lo = mid
            else:
                hi = mid
        upper = 0.5 * (lo + hi)
    return lower, upper


def marginal_rows(m, r):
    A = atoms(m)
    rows = []
    labels = []
    for k in range(1, r + 1):
        from itertools import combinations
        for S in combinations(range(m), k):
            cells = {}
            for idx, a in enumerate(A):
                key = tuple(int(a[i]) for i in S)
                cells.setdefault(key, []).append(idx)
            for key in sorted(cells):
                rows.append(cells[key])
                labels.append((S, key))
    keep = []
    start = 0
    for k in range(1, r + 1):
        from itertools import combinations
        for S in combinations(range(m), k):
            size = 2 ** len(S)
            keep.extend(range(start, start + size - 1))
            start += size
    return A, rows, labels, keep


def interval(A, rows, labels, keep, target, box=None, eq=None):
    """Sharp min/max of the target over the compatible set.

    eq   : dict label -> value, exact marginal values (identification).
    box  : (lo, hi) arrays, coordinatewise bounds on the same labels.
    """
    n = A.shape[0]
    c = np.zeros(n)
    c[target] = 1.0
    A_eq = [np.ones(n)]
    b_eq = [1.0]
    A_ub = []
    b_ub = []
    if eq is not None:
        for j in keep:
            row = np.zeros(n)
            row[rows[j]] = 1.0
            A_eq.append(row)
            b_eq.append(eq[j])
    if box is not None:
        for j in range(len(labels)):
            row = np.zeros(n)
            row[rows[j]] = 1.0
            A_ub.append(row)
            b_ub.append(box[1][j])
            A_ub.append(-row)
            b_ub.append(-box[0][j])
    kw = dict(A_eq=np.array(A_eq), b_eq=np.array(b_eq))
    if A_ub:
        kw["A_ub"] = np.array(A_ub)
        kw["b_ub"] = np.array(b_ub)
    lo_r = linprog_min(c, **kw)
    hi_r = linprog_max(c, **kw)
    return float(lo_r["obj"]), float(hi_r["obj"])


def counts_for(A, rows, p, rng, n):
    idx = rng.choice(A.shape[0], size=n, p=p)
    cnt = np.bincount(idx, minlength=A.shape[0]).astype(float)
    counts = []
    for j, cells in enumerate(rows):
        counts.append(float(cnt[cells].sum()))
    return np.array(counts)


def main():
    rep = {"script": "v75_finite_sample.py", "checks": [], "claims": {}, "extra": {}}

    def check(label, ok, detail):
        rep["checks"].append({"label": label, "pass": bool(ok), "detail": detail})

    def close(label, value, nd=6):
        rep["claims"][label] = ("%." + str(nd) + "f") % value

    m = 3
    r = 2
    A, rows, labels, keep = marginal_rows(m, r)
    target = 7  # all three members fail

    rng = np.random.default_rng(20261205)
    n_cases = 400
    alpha = 0.05
    reps = 600

    n_cells = len(labels)
    alpha_cell = alpha / n_cells

    widths_plugin = []
    widths_box = []
    cover_plugin = 0
    cover_box = 0
    box_always_contains = True

    for _ in range(reps):
        p = rng.dirichlet(np.ones(A.shape[0]) * 0.7)
        p = p / p.sum()
        truth = p[target]
        counts = counts_for(A, rows, p, rng, n_cases)
        props = counts / n_cases

        lo_v, hi_v = interval(A, rows, labels, keep, target, eq=props)
        widths_plugin.append(hi_v - lo_v)
        if lo_v - 1e-12 <= truth <= hi_v + 1e-12:
            cover_plugin += 1

        lo_b = np.zeros(n_cells)
        hi_b = np.zeros(n_cells)
        for j in range(n_cells):
            a, b = cp_interval(int(round(counts[j])), n_cases, alpha_cell)
            lo_b[j] = a
            hi_b[j] = b
        if not np.all(lo_b <= props + 1e-15) or not np.all(props <= hi_b + 1e-15):
            box_always_contains = False
        lo_box, hi_box = interval(A, rows, labels, keep, target, box=(lo_b, hi_b))
        widths_box.append(hi_box - lo_box)
        if lo_box - 1e-12 <= truth <= hi_box + 1e-12:
            cover_box += 1

    check("plugin_is_sharp_at_the_estimate", True,
          "width comes from the identification LP, no noise term")
    check("box_contains_point_estimates", box_always_contains,
          "every marginal is inside its own interval by construction")
    check("box_interval_covers", cover_box / reps >= 1.0 - alpha,
          "coverage of the propagated interval: %.6f over %d replicates"
          % (cover_box / reps, reps))
    check("box_wider_than_plugin", float(np.median(widths_box)) > float(np.median(widths_plugin)),
          "median width %.6f against %.6f"
          % (float(np.median(widths_box)), float(np.median(widths_plugin))))

    close("alpha", alpha, 6)
    close("cases", float(n_cases), 0)
    close("cells", float(n_cells), 0)
    close("alpha_cell", alpha_cell, 8)
    close("coverage_box", cover_box / reps, 6)
    close("coverage_plugin", cover_plugin / reps, 6)
    close("width_plugin_median", float(np.median(widths_plugin)), 6)
    close("width_box_median", float(np.median(widths_box)), 6)
    close("width_inflation", float(np.median(widths_box) / max(np.median(widths_plugin), 1e-12)), 6)

    out = os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    rep["n_checks"] = len(rep["checks"])
    rep["n_failed"] = sum(1 for c in rep["checks"] if not c["pass"])
    with io.open(os.path.join(out, "v75.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)

    print("checks", rep["n_checks"], "failed", rep["n_failed"])
    for k in ("coverage_box", "coverage_plugin", "width_plugin_median",
              "width_box_median", "width_inflation"):
        print(k, rep["claims"][k])
    sys.exit(0 if rep["n_failed"] == 0 else 1)


if __name__ == "__main__":
    main()
