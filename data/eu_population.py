"""EU register: export crossovers of Japan, Korea and China against the EC-12, SITC Rev. 1 three-digit groups, 1962-1999.

Incumbent: extra-EC exports of the twelve members (world minus exports to the other members), from
data/raw/comtrade_ec12_s1_ag3.csv. Challengers: world exports (data/raw/comtrade_s1_ag3.csv). Crossover rule as for
the United States (population_test.crossover): first year in which the challenger's exports reach the incumbent's,
at least 50 million dollars, lead held in three of the next four years. Manufactures only (SITC 5-8).
Output: data/eu_crossovers.csv, data/eu_series.csv
"""
from pathlib import Path
import sys

import pandas as pd

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
EC = {280, 276, 250, 251, 380, 381, 528, 58, 56, 442, 826, 208, 372, 300, 724, 620}


def crossover(ch, us, min_val=5e7):  # same rule as population_test.crossover
    yrs = sorted(set(ch.index) & set(us.index))
    for i, y in enumerate(yrs):
        if ch[y] >= us[y] and ch[y] >= min_val:
            nxt = yrs[i + 1:i + 5]
            if len(nxt) < 2 or sum(ch[yy] >= us[yy] for yy in nxt) >= min(3, len(nxt)):
                return y, (y == yrs[0])
    return None, False


E_ = pd.read_csv(D / "raw/comtrade_ec12_s1_ag3.csv", dtype={"sitc3": str})
E_ = E_[E_.sitc3.str.len() == 3]
world = E_[E_.partner == 0].groupby(["sitc3", "year"]).value.sum()
intra = E_[E_.partner.isin(EC)].groupby(["sitc3", "year"]).value.sum()
x_ec = (world - intra.reindex(world.index).fillna(0)).clip(lower=0).rename("x_ec")
S = pd.read_csv(D / "raw/comtrade_s1_ag3.csv", dtype={"sitc3": str})
S = S[S.sitc3.str.len() == 3]
REP = {"JP": 392, "KR": 410, "CN": 156}
rows, ser = [], []
for ch, rep in REP.items():
    x = S[S.reporter == rep].groupby(["sitc3", "year"]).value.sum().rename("x_ch")
    g = pd.concat([x, x_ec], axis=1).dropna(subset=["x_ec"]).fillna({"x_ch": 0}).reset_index()
    g = g[g.sitc3.str[:1].isin(list("5678"))]
    g["challenger"] = ch
    ser.append(g)
    for code, z in g.groupby("sitc3"):
        z = z.set_index("year")
        if z.x_ch.max() < 5e7:
            continue
        y, cens = crossover(z.x_ch, z.x_ec)
        rows.append({"challenger": ch, "code": code, "crossover_year": y, "crossover_censored": cens,
                     "first_year": int(z.index.min())})
C = pd.DataFrame(rows)
C.to_csv(D / "eu_crossovers.csv", index=False)
pd.concat(ser).rename(columns={"sitc3": "code"}).to_csv(D / "eu_series.csv", index=False)
print(C.groupby("challenger").agg(groups=("code", "size"), crossed=("crossover_year", "count")))
print(C[C.crossover_year.notna()].groupby("challenger").crossover_year.describe())
