"""Referee round 6 (panel review): inference with few clusters and few decisions.

Wild score bootstrap (Kline and Santos 2012) for the Poisson gradient of broad measures against Japan and Korea:
the restricted model (term = 0) is fitted, the score of the tested term is summed by cluster, and cluster scores are
re-weighted with Webb six-point weights (9,999 draws). The statistic is the score divided by its cluster-robust
standard error. Two cluster definitions:
  div      SITC two-digit divisions (25);
  measure  groups linked by a common broad measure form one cluster (union over register scopes), other groups
           are their own cluster; this treats each decision, not each group, as the unit of inference.
Terms: the crossover indicator (raw and with controls), the log export ratio (main gradient, at given challenger exports and US imports) and the challenger-only
ratio (challenger exports over US exports at the group's base level, data/robust_disadvantage.py).
Inputs: data/population_panel.csv, data/broad_register.csv. Output: data/robust_wild.txt
"""
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import patsy
import statsmodels.api as sm

from register_recode import covers

warnings.filterwarnings("ignore")
TEXTILE = ["65", "84"]
D = Path(__file__).resolve().parent
rng = np.random.default_rng(20261130)
reg = pd.read_csv(D / "broad_register.csv", dtype=str)
reg = reg[reg.reach.astype(int) >= 4]

P = pd.read_csv(D / "population_panel.csv", dtype={"code": str})
P = P[P.challenger.isin(["JP", "KR"]) & (P.data == "s1") & ~P.code.str[:2].isin(TEXTILE)].sort_values(
    ["challenger", "code", "year"]).copy()
P["lx_ch"], P["lx_us"], P["lm_us"] = np.log1p(P.x_ch / 1e6), np.log1p(P.x_us / 1e6), np.log1p(P.m_us / 1e6)
P["lr"] = np.clip(np.log((P.x_ch + 1e5) / (P.x_us + 1e5)), -5, 5)
P["b_lx_us"] = P.groupby(["challenger", "code"]).lx_us.transform(lambda s: s.iloc[:3].mean())
P["lr_chonly"] = P.lx_ch - P.b_lx_us
P = P[P.at_risk == 1].copy()
P["fe"] = (P.year.astype(str) + P.challenger).astype(object)
P = P[P.groupby("fe").broad.transform("sum") > 0].copy()
P["grp"] = P.challenger + "_" + P.code
P["div"] = P.code.str[:2]

# measure clusters: union-find over groups that share any broad measure aimed at Japan or Korea
parent = {g: g for g in P.grp.unique()}


def find(g):
    while parent[g] != g:
        parent[g] = parent[parent[g]]
        g = parent[g]
    return g


pairs = P[["grp", "challenger", "code"]].drop_duplicates()
for _, r in reg.iterrows():
    sc = [g for g, t, c in pairs.itertuples(index=False) if t in r.target.split(";") and covers(r, "s1", c)]
    for g in sc[1:]:
        parent[find(g)] = find(sc[0])
P["measure"] = P.grp.map(find)

WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
out = [f"Japan and Korea, SITC Rev. 1, textiles excluded: N={len(P)}, starts={int(P.broad.sum())}, "
       f"{P['div'].nunique()} divisions, {P.measure.nunique()} measure clusters "
       f"({(P.groupby('measure').grp.nunique() > 1).sum()} of them with more than one group)"]


def wild(term, controls, cl, reps=9999, data=None):
    P_ = P if data is None else data
    P_ = P_[P_.groupby("fe").broad.transform("sum") > 0]
    y, Z = patsy.dmatrices(f"broad ~ {controls} + C(fe)", P_, return_type="dataframe")
    x = P_.loc[Z.index, term].to_numpy()
    m0 = sm.GLM(y, Z, family=sm.families.Poisson()).fit(maxiter=300)
    mu, u = m0.mu, y.to_numpy().ravel() - m0.mu
    Zm = Z.to_numpy()
    W = mu[:, None]
    coef = np.linalg.lstsq(Zm * np.sqrt(W), x * np.sqrt(mu), rcond=None)[0]
    xt = x - Zm @ coef
    s = pd.Series(xt * u).groupby(P_.loc[Z.index, cl].to_numpy()).sum().to_numpy()
    t0 = s.sum() / np.sqrt((s ** 2).sum())
    w = np.random.default_rng(20261130).choice(WEBB, size=(reps, len(s)))  # same draws for every test
    ws = w * s
    tb = ws.sum(1) / np.sqrt((ws ** 2).sum(1))
    full = sm.GLM(y, pd.concat([Z, P_.loc[Z.index, [term]]], axis=1), family=sm.families.Poisson()).fit(maxiter=300)
    b = full.params[term]
    return b, t0, np.mean(np.abs(tb) >= abs(t0)), np.mean(tb >= t0), len(s)


for term, controls, label in [("post", "1", "crossover indicator, raw (year x challenger effects only)"),
                              ("post", "lx_ch + lm_us", "crossover indicator, at given challenger exports and US imports"),
                              ("post", "lx_ch + lm_us + lx_us", "crossover indicator, also at given US exports"),
                              ("lr", "lx_ch + lm_us", "log export ratio, at given challenger exports and US imports"),
                              ("lr_chonly", "lm_us", "challenger-only ratio (US exports at base), at given US imports")]:
    for cl in ("div", "measure"):
        b, t0, p2, p1, G = wild(term, controls, cl)
        eff = f"rate ratio {np.exp(b):.2f}" if term == "post" else f"per doubling {np.expm1(b * np.log(2)):+.0%}"
        out.append(f"{label}; clusters={cl} (G={G}): {eff}, score t={t0:.2f}, "
                   f"wild bootstrap p two-sided={p2:.3f}, one-sided={p1:.3f}")
# where the score comes from: share of the cluster-robust score contributed by SITC 67 (iron and steel)
steel = P[P["div"] != "67"]
for term, controls, label in [("lr", "lx_ch + lm_us", "log export ratio"), ("lr_chonly", "lm_us", "challenger-only ratio")]:
    for cl in ("div", "measure"):
        b, t0, p2, p1, G = wild(term, controls, cl, data=steel)
        out.append(f"without SITC 67 (iron and steel; N={len(steel)}, starts={int(steel.broad.sum())}): {label}; clusters={cl} (G={G}): "
                   f"per doubling {np.expm1(b * np.log(2)):+.0%}, score t={t0:.2f}, p two-sided={p2:.3f}, one-sided={p1:.3f}")
(D / "robust_wild.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
