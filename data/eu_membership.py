"""Committee point: the European incumbent with membership by year instead of the fixed EC-12.

Members: EC-6 to 1972 (France, West Germany, Italy, Netherlands, Belgium-Luxembourg), plus the UK, Denmark and Ireland
from 1973, Greece from 1981, Spain and Portugal from 1986. For each year, the incumbent's exports are the extra-Community
exports of the members of that year (exports to the world minus exports to the other members of that year), and import
pressure is the challenger's exports to the members of that year. The tests of data/eu_tests.py (b, c) and the pooled
measure-level placebo of data/pooled_tests.py are rerun with these series.
Inputs: as data/eu_tests.py. Output: data/eu_membership.txt
"""
import contextlib
import io
from pathlib import Path

import numpy as np
import pandas as pd

with contextlib.redirect_stdout(io.StringIO()):
    import eu_tests as T

D = Path(__file__).resolve().parent
EC6 = {250, 251, 280, 276, 380, 381, 528, 58, 56, 442}


def members(y):
    m = set(EC6)
    if y >= 1973:
        m |= {826, 208, 372}
    if y >= 1981:
        m |= {300}
    if y >= 1986:
        m |= {724, 620}
    return m


W = pd.read_csv(D / "raw/comtrade_ec12_s1_ag3.csv", dtype={"sitc3": str})
W = W[W.sitc3.str.len() == 3]
W = W[[r in members(y) for r, y in zip(W.reporter, W.year)]]
world = W[W.partner == 0].groupby(["sitc3", "year"]).value.sum()
intra = W[[p != 0 and p in members(y) for p, y in zip(W.partner, W.year)]].groupby(["sitc3", "year"]).value.sum()
XV = (world - intra.reindex(world.index).fillna(0)).rename("x_ec_v").reset_index().rename(columns={"sitc3": "code"})

M = pd.read_csv(D / "raw/comtrade_ch_to_ec12_s1_ag3.csv", dtype={"sitc3": str})
M = M[(M.sitc3.str.len() == 3).to_numpy() & np.array([p in members(y) for p, y in zip(M.partner, M.year)])]
M = M.assign(challenger=M.reporter.map(T.REP)).groupby(["challenger", "sitc3", "year"]).value.sum().rename("m_ec_v").reset_index()

P = T.P.merge(XV, on=["code", "year"], how="left").merge(M.rename(columns={"sitc3": "code"}), on=["challenger", "code", "year"], how="left")
P["lr"] = np.clip(np.log((P.x_ch + 1e5) / (P.x_ec_v.fillna(0) + 1e5)), -5, 5)
P["lm_ec"] = np.log1p(P.m_ec_v.fillna(0) / 1e6)
P["d4_lm_ec"] = P.groupby(["challenger", "code"]).lm_ec.diff(4)
out = [f"Membership by year: incumbent exports matched for {P.x_ec_v.notna().mean():.3f} of group-years; "
       f"median ratio of extra-Community exports (members of the year) to those of the fixed EC-12 "
       f"{(P.x_ec_v / T.P.x_ec).median():.2f}"]

A = P[P.at_risk == 1].copy()
A["fe"] = (A.year.astype(str) + A.challenger).astype(object)
A["div"] = A.code.str[:2]
out += ["", "(b) Panel, wild score bootstrap over SITC divisions"]
for term, controls, lab in [("lr", "lx_ch + lm_ec", "log export ratio, at given exports and EC imports"),
                            ("lm_ec", "lx_ch", "log imports into the EC, at given challenger exports"),
                            ("d4_lm_ec", "lx_ch + lm_ec", "four-year change of log imports into the EC")]:
    b, t0, p1, G, n, N = T.wild(term, controls, A)
    out.append(f"    {lab}: per doubling {np.expm1(b * np.log(2)):+.0%}; score t={t0:.2f}; wild bootstrap one-sided p={p1:.3f} "
               f"(G={G}, starts={n}, N={N})")

rng = np.random.default_rng(20261130)
out += ["", "(c) Measure-level placebo"]
for var, lab in (("lr", "log export ratio"), ("d4_lm_ec", "four-year change of log imports into the EC")):
    Z = P.set_index(["challenger", "code", "year"])[var]
    obs, sh = [], []
    for _, r in T.R.iterrows():
        grp = [k for k, hs in T.hits.items() if any(mid == r.eu_id for _, mid in hs)]
        if not grp:
            continue
        f = lambda y: np.nanmean([Z.get((c, g, y), np.nan) for c, g in grp])
        o = f(r.year)
        if np.isnan(o):
            continue
        alt = np.array([f(r.year + k) for k in range(-10, 11) if k])
        obs.append(o), sh.append(alt[~np.isnan(alt)])
    draws = np.array([np.mean([rng.choice(a) for a in sh]) for _ in range(10000)])
    out.append(f"    {lab}: {len(obs)} measures; mean at the start {np.mean(obs):.2f}, shifted {draws.mean():.2f}; "
               f"one-sided p={np.mean(draws >= np.mean(obs)):.3f}")
(D / "eu_membership.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
