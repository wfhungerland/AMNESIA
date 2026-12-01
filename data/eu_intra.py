"""Committee point: a second European measure of displacement, inside the Community market.

The measure of data/eu_tests.py compares the challenger's world exports with the EC-12's extra-Community exports. It
leaves out the members' sales in each other's markets, the market the national quotas protected. Here displacement is
measured inside the EC-12 market: the challenger's exports to the EC-12 (m_ec) against the exports of the EC-12 members
to each other (x_in, intra-Community exports, SITC Rev. 1, three-digit groups).
(a) Intra-market crossover: first year in which m_ec reaches x_in, with the lead held in three of the next four years
    (as for the world-market crossover). Pairs of broad measure and target group: start after this crossover?
(b) Panel, as data/eu_tests.py (b): log intra-market ratio at given challenger exports; wild score bootstrap.
(c) Measure-level placebo: mean log intra-market ratio of the covered groups in the start year against shifted years.
Inputs: as data/eu_tests.py, plus data/raw/comtrade_ec12_s1_ag3.csv. Output: data/eu_intra.txt
"""
import contextlib
import io
from pathlib import Path

import numpy as np
import pandas as pd

with contextlib.redirect_stdout(io.StringIO()):
    import eu_tests as T  # builds P (group series), hits, R and the wild bootstrap; rewrites eu_tests.txt unchanged

D = Path(__file__).resolve().parent
same = {280: 276, 276: 280, 250: 251, 251: 250, 380: 381, 381: 380}
W = pd.read_csv(D / "raw/comtrade_ec12_s1_ag3.csv", dtype={"sitc3": str})
W = W[(W.partner != 0) & W.partner.isin(T.EC) & (W.partner != W.reporter) & (W.partner != W.reporter.map(same))]
W = W[~((W.reporter == 58) & W.partner.isin([56, 442])) & ~(W.reporter.isin([56, 442]) & (W.partner == 58))]
X_IN = W[W.sitc3.str.len() == 3].groupby(["sitc3", "year"]).value.sum().rename("x_in").reset_index().rename(columns={"sitc3": "code"})

P = T.P.merge(X_IN, on=["code", "year"], how="left")
P["lr_in"] = np.clip(np.log((P.m_ec.fillna(0) + 1e5) / (P.x_in.fillna(0) + 1e5)), -8, 5)
out = [f"Intra-Community exports matched for {P.x_in.notna().mean():.3f} of group-years; "
       f"median ratio of challenger exports to the EC-12 to intra-EC exports {np.exp(P.lr_in.median()):.3f}"]


def crossover(z):
    z = z.sort_values("year")
    lead = (z.m_ec.fillna(0) >= z.x_in).to_numpy()
    for i in range(len(z)):
        nxt = lead[i + 1:i + 5]
        if lead[i] and (len(nxt) < 4 or nxt.sum() >= 3):
            return int(z.year.iloc[i])
    return np.nan


CI = P.groupby(["challenger", "code"]).apply(crossover).rename("cross_in").reset_index()
out.append(f"Groups with an intra-market crossover: {int(CI.cross_in.notna().sum())} of {len(CI)}")

# (a) pairs
rows = []
for (ch, code), hs in T.hits.items():
    for y, mid in hs:
        c = CI[(CI.challenger == ch) & (CI.code == code)].cross_in
        c = c.iloc[0] if len(c) else np.nan
        z = P[(P.challenger == ch) & (P.code == code)].set_index("year").lr_in
        rows.append({"eu_id": mid, "challenger": ch, "code": code, "year": y, "cross_in": c,
                     "lr_in_at_start": round(z.get(y, np.nan), 2), "lr_in_4y_before": round(z.get(y - 4, np.nan), 2)})
Q = pd.DataFrame(rows)
out += ["", "(a) Pairs of broad EU measure and target group, intra-market crossover", Q.to_string(index=False),
        f"after the intra-market crossover: {int((Q.cross_in <= Q.year).sum())}; before: {int((Q.cross_in > Q.year).sum())}; "
        f"never crossed: {int(Q.cross_in.isna().sum())}; intra-market ratio higher than four years before: "
        f"{int((Q.lr_in_at_start > Q.lr_in_4y_before).sum())} of {int(Q.lr_in_4y_before.notna().sum())}"]

# (b) panel
A = P[P.at_risk == 1].copy()
A["fe"] = (A.year.astype(str) + A.challenger).astype(object)
A["div"] = A.code.str[:2]
out += ["", "(b) Panel, Poisson with year x challenger effects, wild score bootstrap over SITC divisions"]
for term, controls, lab in [("lr_in", "lx_ch", "log intra-market ratio, at given challenger exports"),
                            ("lr_in", "lx_ch + lr", "log intra-market ratio, at given exports and the world-market ratio"),
                            ("lr", "lx_ch + lr_in", "world-market ratio, at given exports and the intra-market ratio")]:
    try:
        b, t0, p1, G, n, N = T.wild(term, controls, A)
        out.append(f"    {lab}: per doubling {np.expm1(b * np.log(2)):+.0%}; score t={t0:.2f}; wild bootstrap one-sided p={p1:.3f} "
                   f"(G={G}, starts={n}, N={N})")
    except Exception as e:
        out.append(f"    {lab}: not estimable ({type(e).__name__})")

# (c) placebo
rng = np.random.default_rng(20261202)
Z = P.set_index(["challenger", "code", "year"]).lr_in
obs, sh, ids = [], [], []
for _, r in T.R.iterrows():
    grp = [k for k, hs in T.hits.items() if any(mid == r.eu_id for _, mid in hs)]
    if not grp:
        continue
    f = lambda y: np.nanmean([Z.get((c, g, y), np.nan) for c, g in grp])
    o = f(r.year)
    if np.isnan(o):
        continue
    alt = np.array([f(r.year + k) for k in range(-10, 11) if k])
    obs.append(o), sh.append(alt[~np.isnan(alt)]), ids.append(r.eu_id)
draws = np.array([np.mean([rng.choice(a) for a in sh]) for _ in range(10000)])
out += ["", f"(c) Measure-level placebo, log intra-market ratio: {len(obs)} measures; mean at the start {np.mean(obs):.2f}, "
            f"shifted {draws.mean():.2f}; one-sided p={np.mean(draws >= np.mean(obs)):.3f}",
        "    " + "; ".join(f"{i} {o:.2f}" for i, o in zip(ids, obs))]
(D / "eu_intra.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
