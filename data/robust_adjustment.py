"""Panel review (Giersch): did broad measures ease or delay adjustment in the protected American industries?

Displaced groups of Japan and Korea (SITC Rev. 1, textiles excluded, data/population_weight.csv). For each group,
NBER-CES industries (NAICS 1997) are mapped to the group by the share of their HS10 lines (as for employment) and
weighted by shipments. Outcomes, average annual log changes over the ten years after the export crossover, minus
the same over the five years before: TFP (tfp5), real shipments (vship / piship) and employment.
Groups with a broad measure within ten years are compared with groups without. The direction is open, so the
p-values are two-sided permutation p-values (10,000 draws).
Output: data/robust_adjustment.txt
"""
from pathlib import Path
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
rng = np.random.default_rng(20261130)
n = pd.read_csv(D / "raw/nberces/n1997.csv", dtype={"naics": str})[["naics", "year", "emp", "vship", "piship", "tfp5"]]
n["rship"] = n.vship / n.piship
c = pd.read_excel(D / "raw/census/impconcord02.xls", dtype=str)
c = c[c.NAICS.str[:1] == "3"].assign(hs6=lambda z: z.COMMODITY.str[:6])
w1 = pd.read_csv(D / "raw/wits/H0_S1/JobID-9_Concordance_H0_to_S1.CSV", dtype=str, encoding="latin1").iloc[:, [0, 2]]
w1.columns = ["hs6", "s1"]
c["code"] = c.hs6.map(w1.assign(g=w1.s1.str[:3]).groupby("hs6").g.first())
k = c.dropna(subset=["code"]).groupby(["NAICS", "code"]).size().rename("k").reset_index().rename(columns={"NAICS": "naics"})
k["share"] = k.k / k.groupby("naics").k.transform("sum")

W = pd.read_csv(D / "population_weight.csv", dtype={"code": str})
W = W[(W.data == "s1") & ~W.code.str[:2].isin(["65", "84"])].copy()


def growth(code, a, b):
    s = k[k.code == code]
    z = n[n.naics.isin(s.naics) & n.year.isin([a, b])].merge(s, on="naics")
    if z.year.nunique() < 2:
        return {}
    z["wt"] = z.vship * z.share
    base = z[z.year == a].set_index("naics").wt
    r = {}
    for v in ("tfp5", "rship", "emp"):
        p = z.pivot_table(index="naics", columns="year", values=v)
        g = np.log(p[b] / p[a]) / (b - a)
        ok = g.notna() & np.isfinite(g) & base.reindex(g.index).notna()
        r[v] = np.average(g[ok], weights=base.reindex(g.index)[ok]) if ok.any() else np.nan
    return r


rows = []
for _, r in W.iterrows():
    cy = int(r.crossover_year)
    pre, post = growth(r.code, max(cy - 5, 1958), cy), growth(r.code, cy, min(cy + 10, 2018))
    if pre and post:
        rows.append({"challenger": r.challenger, "code": r.code, "broad10": r.broad10,
                     **{f"d_{v}": post[v] - pre[v] for v in post}, **{f"post_{v}": post[v] for v in post}})
R = pd.DataFrame(rows)
out = [f"Displaced groups with NBER-CES data: {len(R)} of {len(W)}; with a broad measure within ten years: {int(R.broad10.sum())}"]
for v, lab in (("tfp5", "TFP"), ("rship", "real shipments"), ("emp", "employment")):
    for pre_ in ("post", "d"):
        x = R[f"{pre_}_{v}"].to_numpy()
        g = R.broad10.to_numpy().astype(bool)
        ok = ~np.isnan(x)
        x, g = x[ok], g[ok]
        obs = x[g].mean() - x[~g].mean()
        perm = np.array([(lambda m: x[m].mean() - x[~m].mean())(rng.permutation(g)) for _ in range(10000)])
        what = "ten years after the crossover" if pre_ == "post" else "after minus before"
        out.append(f"{lab}, annual log change, {what}: with measure {100 * x[g].mean():+.2f}%, without {100 * x[~g].mean():+.2f}% "
                   f"(n={g.sum()}/{(~g).sum()}); difference {100 * obs:+.2f} points, two-sided p={np.mean(np.abs(perm) >= abs(obs)):.3f}")
(D / "robust_adjustment.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
