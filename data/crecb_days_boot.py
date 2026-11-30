"""Panel review (Pfister): sampling error of the sector-volume test in the bound Congressional Record, 1955-1994.

The test compares mentions of sector words per million words in the five years before the export crossover between
displaced sectors with and without a later broad measure (data/crecb_share.py; Table 6). The 1955-1994 measure rests
on 20 sampled sitting days per year. This script counts sector words by day, redraws 20 days per year with
replacement (1,000 draws; sectors whose pre-crossover window lies after 1994 come from the
full daily Record and keep their published value) and recomputes the volumes, the ratio of the two group means and the exact one-sided
permutation p-value in each draw.
Day counts are cached in data/ds1_share_sector_days.csv (--rebuild reads all sampled days again).
Output: data/crecb_days_boot.txt
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
import crecb_korea as K  # noqa: E402
from crec_filter import JP_FINE_RX, JWORD  # noqa: E402
from crec_stats import perm_p  # noqa: E402
from crecb_salience import docs, tokens  # noqa: E402
from crecb_share import share_counts  # noqa: E402

F = D / "ds1_share_sector_days.csv"
if not F.exists() or "--rebuild" in sys.argv:
    rows = []
    for y, d, s, t in docs():
        if s != "CRECB":
            continue
        w = tokens(t)
        rj = share_counts(w, JWORD, JP_FINE_RX)
        rk = share_counts(tokens(K.DROP.sub(" ", t)), K.KWORD, K.KR_RX)
        base = {"year": y, "day": d, "words": len(w)}
        rows += [dict(base, challenger="JP", sector=k[2:], sector_words=v) for k, v in rj.items() if k.startswith("n_")]
        rows += [dict(base, challenger="KR", sector=k[2:], sector_words=v) for k, v in rk.items() if k.startswith("n_")]
    pd.DataFrame(rows).to_csv(F, index=False)
X = pd.read_csv(F)
T = pd.read_csv(D / "ds1_share_test.csv")
rng = np.random.default_rng(20261130)
out = []
# check: the day counts reproduce the published volumes
for ch in ("JP", "KR"):
    z = T[(T.challenger == ch) & T.volume_pre.notna()]
    out.append(f"{ch}: {X[X.challenger == ch].day.nunique()} sampled days; {len(z)} sectors with a pre-crossover volume")

days = X[["year", "day", "words"]].drop_duplicates()


def volumes(pick):
    """pick: DataFrame of (year, day, weight) -> volume_pre per (challenger, sector)."""
    W = pick.merge(days, on=["year", "day"])
    wy = (W.words * W.k).groupby(W.year).sum()
    S = X.merge(pick, on=["year", "day"])
    sy = (S.sector_words * S.k).groupby([S.challenger, S.sector, S.year]).sum()
    res = {}
    for _, r in T[T.volume_pre.notna()].iterrows():
        a, b = r.crossover_year - 5, r.crossover_year - 1
        try:
            s = sy.loc[(r.challenger, r.sector)]
        except KeyError:
            s = pd.Series(dtype=float)
        if b > 1994:  # window in the daily Record (1995 onwards), read in full: no sampling error, published value
            res[(r.challenger, r.sector)] = r.volume_pre
            continue
        num = s[(s.index >= a) & (s.index <= b)].sum()
        den = wy[(wy.index >= a) & (wy.index <= b)].sum()
        res[(r.challenger, r.sector)] = 1e6 * num / den
    return res


obs = volumes(days[["year", "day"]].assign(k=1))
for ch in ("JP", "KR"):
    z = T[(T.challenger == ch) & T.volume_pre.notna()]
    v = np.array([obs[(ch, s)] for s in z.sector])
    out.append(f"{ch}: recomputed volume_pre with/without {v[z.measure.to_numpy()].mean():.1f} / {v[~z.measure.to_numpy()].mean():.1f}")
draws = {"JP": [], "KR": []}
by_year = {y: g.day.to_numpy() for y, g in days.groupby("year")}
for _ in range(1000):
    pick = pd.concat([pd.DataFrame({"year": y, "day": rng.choice(d, len(d), replace=True)}) for y, d in by_year.items()])
    pick = pick.groupby(["year", "day"]).size().rename("k").reset_index()
    vb = volumes(pick)
    for ch in ("JP", "KR"):
        z = T[(T.challenger == ch) & T.volume_pre.notna()]
        v = pd.Series([vb[(ch, s)] for s in z.sector], index=z.index)
        m = z.measure.to_numpy()
        _, p, _, _ = perm_p(v, z.measure)
        draws[ch].append((v[m].mean() / max(v[~m].mean(), 1e-9), p))
for ch in ("JP", "KR"):
    a = np.array(draws[ch])
    out.append(f"{ch}: ratio of means with/without, bootstrap over days: median {np.median(a[:, 0]):.1f}, "
               f"95% {np.percentile(a[:, 0], 2.5):.1f}-{np.percentile(a[:, 0], 97.5):.1f}; "
               f"permutation p median {np.median(a[:, 1]):.3f}, share of draws with p<0.05: {np.mean(a[:, 1] < 0.05):.2f}")
(D / "crecb_days_boot.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
