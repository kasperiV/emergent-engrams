"""Emergent Engrams, Lock 1 archive: null simulations behind the 'Why the seed' figures of plan v0.4.

Specification (ChatGPT lock read, edit C5)
- Design: 40 seeds, five models, two conditions A and B, one binary outcome per model, seed and condition.
- Baseline rate 0.30 in both conditions, so the mean effect is zero.
- Seed effects are shared by the five models: one draw per simulated seed, broadcast to all models.
- "difference" generator (the spread): d ~ Normal(0, spread). Rates pA = clip(0.30 - d/2, 0, 1) and
  pB = clip(0.30 + d/2, 0, 1). The spread is the standard deviation of the seed's B minus A difference
  in rates, before clipping. With base 0.30 and spread 0.30, clipping is rare and not corrected for.
- "same effect in both conditions" generator: e ~ Normal(0, 0.15); pA = pB = clip(0.30 + e, 0, 1).
- "independent effects per condition" generator: eA, eB ~ Normal(0, 0.15) independently; pA = clip(0.30 + eA),
  pB = clip(0.30 + eB). It is run first in part 1 only because the archived run did so; its figure is not cited.
- Given the seed's rates, outcomes are independent across models and conditions (Bernoulli).
- Tests at two-sided 0.05: (1) seed-level exact sign-flip test on the seed sums over models of B minus A;
  (2) pair-level exact sign test pooled over all model and seed pairs, which treats the pairs as independent.
- 200,000 simulated studies per cell, drawn in chunks of 25,000.
- Random number generator: numpy.random.default_rng. Part 1 uses seed 2026121602 and runs the three
  generators in the order below at spread 0.15. Part 2 uses seed 2026121603 and runs the difference generator
  at spread 0.15 and then 0.30. The figures depend on this order, because the generators share one stream.

Figures cited in plan v0.4 and the run that produced them (Claude Science notebook, 16.12.2026):
- spread 0.15: pair-level 5.94%, seed-level 3.95%            (part 1, difference)
- spread 0.30: pair-level 11.87%, seed-level 4.15%           (part 2, second line)
- shared seed effect, sd 0.15: pair-level 3.75%, seed-level 3.74%   (part 1, same effect)
"""
import time
from math import comb

import numpy as np
from scipy.stats import binom

BP = [np.array([comb(c, j) for j in range(c + 1)], dtype=float) / 2.0**c for c in range(0, 101)]
_tail_cache = {}


def tail_for(counts):
    t = _tail_cache.get(counts)
    if t is not None:
        return t
    pmf = np.array([1.0])
    for k, c in enumerate(counts, start=1):
        if c == 0:
            continue
        arr = np.zeros(2 * k * c + 1)
        arr[::2 * k] = BP[c]
        pmf = np.convolve(pmf, arr)
    half = (len(pmf) - 1) // 2
    vals = np.abs(np.arange(len(pmf)) - half)
    tail = np.bincount(vals, weights=pmf, minlength=half + 1)[::-1].cumsum()[::-1]
    _tail_cache[counts] = tail
    return tail


def cluster_p(D):
    """Exact two-sided sign-flip p-value with the seed as the unit. D: (R, n) seed sums over models."""
    T = np.abs(D.sum(axis=1))
    A = np.abs(D)
    C = np.stack([(A == k).sum(axis=1) for k in range(1, 6)], axis=1)
    uniq, inv = np.unique(C, axis=0, return_inverse=True)
    inv = np.asarray(inv).ravel()
    p = np.empty(len(T))
    order = np.argsort(inv, kind="stable")
    bounds = np.searchsorted(inv[order], np.arange(len(uniq) + 1))
    for u in range(len(uniq)):
        idx = order[bounds[u]:bounds[u + 1]]
        p[idx] = tail_for(tuple(int(x) for x in uniq[u]))[T[idx]]
    return p


def pair_p(d):
    """Exact two-sided sign test pooled over all (model, seed) pairs."""
    kpos = (d == 1).sum(axis=(1, 2))
    kneg = (d == -1).sum(axis=(1, 2))
    K = kpos + kneg
    p = np.minimum(1.0, 2 * binom.cdf(np.minimum(kpos, kneg), K, 0.5))
    p[K == 0] = 1.0
    return p


def run(rng, kind, sd, n=40, base=0.30, M=5, R=200000, chunk=25000):
    rc = rp = done = 0
    while done < R:
        r = min(chunk, R - done)
        if kind == "independent effects per condition":
            ea = rng.normal(0, sd, size=(r, n, 1))
            eb = rng.normal(0, sd, size=(r, n, 1))
        elif kind == "difference":
            dlt = rng.normal(0, sd, size=(r, n, 1))
            ea, eb = -dlt / 2, dlt / 2
        elif kind == "same effect in both conditions":
            ea = rng.normal(0, sd, size=(r, n, 1))
            eb = ea
        else:
            raise ValueError(kind)
        PA = np.clip(base + ea, 0, 1)
        PB = np.clip(base + eb, 0, 1)
        ya = rng.random((r, n, M)) < PA
        yb = rng.random((r, n, M)) < PB
        d = yb.astype(np.int8) - ya.astype(np.int8)
        rc += int((cluster_p(d.sum(axis=2).astype(np.int16)) <= 0.05).sum())
        rp += int((pair_p(d) <= 0.05).sum())
        done += r
    return rc / R, rp / R


def main():
    t0 = time.time()
    results = {}
    rng = np.random.default_rng(2026121602)
    for kind in ("independent effects per condition", "difference", "same effect in both conditions"):
        results[("part 1", kind, 0.15)] = run(rng, kind, 0.15)
    rng = np.random.default_rng(2026121603)
    for sd in (0.15, 0.30):
        results[("part 2", "difference", sd)] = run(rng, "difference", sd)
    for (part, kind, sd), (c, p) in results.items():
        print(f"{part} | {kind:34s} | sd {sd:.2f} | seed-level {c:.4f} | pair-level {p:.4f}")
    print("elapsed", round(time.time() - t0), "s")
    return results


if __name__ == "__main__":
    main()
