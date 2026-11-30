"""Panel review (Meissner, Redding): the American home market instead of world exports.

Import penetration of the US market by the challenger: US imports from the challenger over US shipments of the
group. Shipments: NBER-CES Manufacturing Industry Database (NAICS 1997, vship, million USD), allocated to SITC Rev. 1
groups by the share of each industry's HS10 lines (Census import concordance 2002, WITS HS-SITC), as for
employment in population_employment.py. Japan and Korea, textiles excluded, groups at risk, Poisson with
year x challenger effects, errors clustered by SITC division.
Note: with year x challenger effects, the log export ratio equals the log of the challenger's revealed comparative
advantage relative to the United States (Balassa), since the two countries' total exports are absorbed.
Output: data/robust_homemarket.txt
"""
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
D = Path(__file__).resolve().parent
TEXTILE = ["65", "84"]
n = pd.read_csv(D / "raw/nberces/n1997.csv", dtype={"naics": str})[["naics", "year", "vship"]]
c = pd.read_excel(D / "raw/census/impconcord02.xls", dtype=str)
c = c[c.NAICS.str[:1] == "3"].assign(hs6=lambda z: z.COMMODITY.str[:6])
w1 = pd.read_csv(D / "raw/wits/H0_S1/JobID-9_Concordance_H0_to_S1.CSV", dtype=str, encoding="latin1").iloc[:, [0, 2]]
w1.columns = ["hs6", "s1"]
c["code"] = c.hs6.map(w1.assign(g=w1.s1.str[:3]).groupby("hs6").g.first())
k = c.dropna(subset=["code"]).groupby(["NAICS", "code"]).size().rename("k").reset_index()
k["share"] = k.k / k.groupby("NAICS").k.transform("sum")
S = n.merge(k.rename(columns={"NAICS": "naics"}), on="naics")
S = S.assign(v=S.vship * S.share).groupby(["code", "year"]).v.sum().rename("ship").reset_index()

P = pd.read_csv(D / "population_panel.csv", dtype={"code": str})
P = P[P.challenger.isin(["JP", "KR"]) & (P.data == "s1") & (P.at_risk == 1) & ~P.code.str[:2].isin(TEXTILE)].copy()
P = P.merge(S, on=["code", "year"], how="left")
P["lx_ch"], P["lm_us"] = np.log1p(P.x_ch / 1e6), np.log1p(P.m_us / 1e6)
P["lr"] = np.clip(np.log((P.x_ch + 1e5) / (P.x_us + 1e5)), -5, 5)
P["lip"] = np.clip(np.log((P.m_us + 1e5) / (P.ship * 1e6 + 1e5)), -12, 2)
P["fe"] = (P.year.astype(str) + P.challenger).astype(object)
P["div"] = P.code.str[:2].astype(object)
out = [f"Shipments matched for {P.ship.notna().mean():.3f} of group-years at risk ({int(P[P.ship.notna()].broad.sum())} of "
       f"{int(P.broad.sum())} starts); median import penetration {np.exp(P.lip.median()):.3%}"]
Q = P.dropna(subset=["ship"])
Q = Q[Q.groupby("fe").broad.transform("sum") > 0]


def fit(rhs, label, terms):
    m = smf.glm(f"broad ~ {rhs} + C(fe)", data=Q, family=sm.families.Poisson()).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(Q["div"])[0]}, maxiter=300)
    parts = []
    for t in terms:
        lo, hi = m.conf_int().loc[t]
        parts.append(f"{t} per doubling {np.expm1(m.params[t] * np.log(2)):+.0%} "
                     f"({np.expm1(lo * np.log(2)):+.0%} to {np.expm1(hi * np.log(2)):+.0%}), p={m.pvalues[t]:.3f}")
    out.append(f"{label} (N={int(m.nobs)}, starts={int(Q.broad.sum())}): " + "; ".join(parts))


fit("lr + lx_ch + lm_us", "(1) log export ratio, main specification, same sample", ["lr"])
fit("lip + lx_ch", "(2) log import penetration of the US market, at given challenger exports", ["lip"])
fit("lr + lip + lx_ch", "(3) both", ["lr", "lip"])
(D / "robust_homemarket.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
