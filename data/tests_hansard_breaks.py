"""Panel review (Wolf): formal break test for attention to Germany in Hansard, and sensitivity to the title filter.

Series: log(1 + mentions of Germany per 100,000 words of economic debates), 1850-1914 (data/ds1_hansard_sections.csv).
(1) sup-F test for one break in the mean, 15 per cent trimming; p-value from a moving-block bootstrap (block length
    5 years, 9,999 draws) of the demeaned series, i.e. under the null of no break; Andrews (1993) 5 per cent critical
    value for one parameter and 15 per cent trimming: 8.85.
(2) Title filter: best single break and best pair of breaks (least squares, segments of at least 5 years) when each
    stem of the filter is dropped in turn (debates matched only by that stem leave), and for a narrow core filter.
Output: data/tests_hansard_breaks.txt
"""
import itertools
import re
from pathlib import Path

import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
ECON = ["trade", "tariff", "commerc", "import", "export", "duty", "duties", "customs", "manufactur",
        "industr", "merchandise", "bount", "shipping", "navigation", "patent", "depression",
        "dumping", "free trade", "fair trade", "protection", "sugar", "iron", "steel", "coal",
        "cotton", "woollen", "textile", "chemical", "dye", "cutlery", "competition", "fiscal",
        "preference", "most favoured", "consular"]
CORE = ["trade", "tariff", "commerc", "import", "export", "duty", "duties", "customs", "dumping",
        "free trade", "fair trade", "protection", "bount", "fiscal", "preference", "most favoured"]
S = pd.read_csv(D / "ds1_hansard_sections.csv")
S = S[S.econ & S.fetched].copy()
S["t"] = S.title.str.lower()
YEARS = np.arange(1850, 1915)
rng = np.random.default_rng(20261130)
out = []


def series(sub):
    g = sub.groupby("year")[["target_hits", "words"]].sum().reindex(YEARS)
    return np.log1p(g.target_hits / g.words * 1e5).fillna(0).to_numpy()


def sse(y):
    return ((y - y.mean()) ** 2).sum()


def best(y, k, minseg=5):
    n, b = len(y), None
    for bp in itertools.combinations(range(minseg, n - minseg + 1), k):
        if any(q - p < minseg for p, q in zip(bp, bp[1:])):
            continue
        pts = (0,) + bp + (n,)
        s = sum(sse(y[a:c]) for a, c in zip(pts, pts[1:]))
        if b is None or s < b[0]:
            b = (s, bp)
    return [int(YEARS[i]) for i in b[1]]


def supf(y, trim=0.15):
    n = len(y)
    lo, hi = int(np.floor(trim * n)), int(np.ceil((1 - trim) * n))
    s0 = sse(y)
    f = [((s0 - sse(y[:k]) - sse(y[k:])) / ((sse(y[:k]) + sse(y[k:])) / (n - 2))) for k in range(lo, hi)]
    return max(f), int(YEARS[lo + int(np.argmax(f))])


y = series(S)
F, yr = supf(y)
e = y - y.mean()
L, n = 5, len(e)
Fb = []
for _ in range(9999):
    starts = rng.integers(0, n - L + 1, int(np.ceil(n / L)))
    yb = np.concatenate([e[s:s + L] for s in starts])[:n]
    Fb.append(supf(yb)[0])
out.append(f"(1) sup-F one break: F={F:.1f} at {yr}; block-bootstrap p={np.mean(np.array(Fb) >= F):.4f}; "
           f"Andrews 5% critical value 8.85")
out.append(f"(2) full filter ({len(S)} debates): one break {best(y, 1)}, two breaks {best(y, 2)}")


def match(t, stems):
    return any(s in t for s in stems)


ones, twos = [], []
for s in ECON:
    rest = [x for x in ECON if x != s]
    sub = S[S.t.map(lambda t: match(t, rest))]
    b1, b2 = best(series(sub), 1), best(series(sub), 2)
    ones.append(b1[0]); twos.append(tuple(b2))
    if b1 != best(y, 1) or b2 != best(y, 2):
        out.append(f"    without '{s}' ({len(S) - len(sub)} debates leave): one break {b1}, two breaks {b2}")
out.append(f"    leave-one-stem-out over {len(ECON)} stems: single break in {sorted(set(ones))}; "
           f"pairs {sorted(set(twos))}")
sub = S[S.t.map(lambda t: match(t, CORE))]
out.append(f"    narrow core filter ({len(sub)} debates): one break {best(series(sub), 1)}, two breaks {best(series(sub), 2)}")
(D / "tests_hansard_breaks.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
