"""Committee point: one decision-level test across both incumbents (United States and European Community).

Unit: a broad measure (IR 4-5, outside textiles, dated) and one target challenger, Japan, Korea or China.
United States: register entries against Japan and Korea, SITC Rev. 1, as in data/robust_measure.py (part c).
European Community: register entries of data/eu_register.csv, as in data/eu_tests.py (part c).
For each unit we take the mean over its covered groups, in the start year, of
  (1) the log ratio of the challenger's exports to the incumbent's (world exports for the US, extra-EC exports of the EC-12),
  (2) the four-year change in log imports from the challenger into the incumbent's market.
Placebo: the start year is shifted by -10..+10 (0 excluded), independently for each unit, 10,000 joint draws.
Pooled statistic: mean over units of (value at the start minus the unit's mean over shifted years), so that the two
incumbents' different export bases do not drive the pooled result. One-sided p: share of draws at least as high.
Also reported: the pair test of the registers (start after the world-market crossover), pooled.
Inputs: data/population_panel.csv, data/broad_register.csv, data/eu_series.csv, data/eu_register.csv,
data/raw/comtrade_ch_to_ec12_s1_ag3.csv. Output: data/pooled_tests.txt
"""
from pathlib import Path
import warnings

import numpy as np
import pandas as pd

from register_recode import covers as us_covers

warnings.filterwarnings("ignore")
D = Path(__file__).resolve().parent
TEXTILE = ("65", "84")
SHIFTS = [k for k in range(-10, 11) if k]
rng = np.random.default_rng(20261202)
out = []

# --- United States: Japan and Korea, SITC Rev. 1
U = pd.read_csv(D / "population_panel.csv", dtype={"code": str})
U = U[U.challenger.isin(["JP", "KR"]) & (U.data == "s1") & ~U.code.str[:2].isin(TEXTILE)].sort_values(["challenger", "code", "year"])
U["lr"] = np.clip(np.log((U.x_ch + 1e5) / (U.x_us + 1e5)), -5, 5)
U["lm"] = np.log1p(U.m_us / 1e6)
U["d4_lm"] = U.groupby(["challenger", "code"]).lm.diff(4)
ureg = pd.read_csv(D / "broad_register.csv", dtype=str)
ureg = ureg[ureg.reach.astype(int) >= 4]
UG = {"B-02", "B-17", "B-19"}  # global measures, as in robust_measure.py

# --- European Community: Japan, Korea, China (from 1984), SITC Rev. 1
EC = {280, 276, 250, 251, 380, 381, 528, 58, 56, 442, 826, 208, 372, 300, 724, 620}
REP = {392: "JP", 410: "KR", 156: "CN"}
E = pd.read_csv(D / "eu_series.csv", dtype={"code": str})
M = pd.read_csv(D / "raw/comtrade_ch_to_ec12_s1_ag3.csv", dtype={"sitc3": str})
M = M[M.partner.isin(EC) & (M.sitc3.str.len() == 3)]
M = M.assign(challenger=M.reporter.map(REP)).groupby(["challenger", "sitc3", "year"]).value.sum().rename("m_ec").reset_index()
E = E.merge(M.rename(columns={"sitc3": "code"}), on=["challenger", "code", "year"], how="left")
E = E[~E.code.str[:2].isin(TEXTILE) & ((E.challenger != "CN") | (E.year >= 1984))].sort_values(["challenger", "code", "year"])
E = E[E.groupby(["challenger", "code"]).x_ch.transform("max") >= 5e7]
E["lr"] = np.clip(np.log((E.x_ch + 1e5) / (E.x_ec + 1e5)), -5, 5)
E["lm"] = np.log1p(E.m_ec.fillna(0) / 1e6)
E["d4_lm"] = E.groupby(["challenger", "code"]).lm.diff(4)
ereg = pd.read_csv(D / "eu_register.csv", dtype={"codes_s1": str})
ereg = ereg[(ereg.reach >= 4) & ~ereg.textile & ereg.year.notna()].copy()


def eu_covers(r, ch, code):
    return ch in r.target.split(";") and any(code.startswith(k) for k in r.codes_s1.split(";"))


def units(P, reg, idcol, cov, skip, var):
    Z = P.set_index(["challenger", "code", "year"])[var]
    rows = []
    for _, r in reg.iterrows():
        if r[idcol] in skip:
            continue
        for t in str(r.target).split(";"):
            if t not in ("JP", "KR", "CN"):
                continue
            grp = [c for c in P[P.challenger == t].code.unique() if cov(r, t, c)]
            if not grp:
                continue
            f = lambda y: np.nanmean([Z.get((t, c, y), np.nan) for c in grp])
            y0 = int(float(r.year))
            o = f(y0)
            alt = np.array([f(y0 + k) for k in SHIFTS])
            alt = alt[~np.isnan(alt)]
            if np.isnan(o) or not len(alt):
                continue
            rows.append((r[idcol], t, o, alt))
    return rows


def placebo(rows):
    obs = np.array([o - a.mean() for _, _, o, a in rows])
    draws = np.array([np.mean([rng.choice(a) - a.mean() for _, _, _, a in rows]) for _ in range(10000)])
    return obs.mean(), np.mean(draws >= obs.mean()), len(rows)


lab = {"lr": "log export ratio", "d4_lm": "four-year change in log imports from the challenger"}
for var in ("lr", "d4_lm"):
    us = units(U, ureg, "instrument_id", lambda r, t, c: t in r.target.split(";") and us_covers(r, "s1", c), UG, var)
    eu = units(E, ereg, "eu_id", eu_covers, set(), var)
    out.append(f"== {lab[var]} at the start, minus the mean over shifted years")
    for name, rows in (("United States", us), ("European Community", eu), ("pooled", us + eu)):
        d, p, n = placebo(rows)
        out.append(f"  {name}: {n} measure-target units; mean difference {d:+.2f}; one-sided placebo p={p:.4f}")
    out.append("    units: " + "; ".join(f"{i} {t} {o - a.mean():+.2f}" for i, t, o, a in us + eu))

# by stated legal ground (data/register_ground.csv): log export ratio
G = pd.read_csv(D / "register_ground.csv").set_index("measure_id").ground
rows = units(U, ureg, "instrument_id", lambda r, t, c: t in r.target.split(";") and us_covers(r, "s1", c), UG, "lr") + \
       units(E, ereg, "eu_id", eu_covers, set(), "lr")
out += ["", "== log export ratio by stated legal ground, both incumbents"]
for g in ["import injury", "no formal finding", "unfair trade", "retaliation", "national security"]:
    sub = [r for r in rows if G.get(r[0]) == g]
    if sub:
        d, p, n = placebo(sub)
        out.append(f"  {g}: {n} units; mean difference {d:+.2f}; one-sided placebo p={p:.4f}")
sub = [r for r in rows if G.get(r[0]) != "import injury"]
d, p, n = placebo(sub)
out.append(f"  all grounds other than import injury: {n} units; mean difference {d:+.2f}; one-sided placebo p={p:.4f}")

# pooled pair test of the registers: start after the world-market crossover (outside textiles)
pairs = pd.read_csv(D / "eu_pairs.csv")
eu_after, eu_before = int(pairs.after_crossover.sum()), int((~pairs.after_crossover & ~pairs.never_crossed).sum())
txt = (D / "population_test.txt").read_text()
out += ["", "Pair test, both registers (US figures from data/population_test.txt, all sectors):",
        f"  European Community, outside textiles: {eu_after} after the world-market crossover, {eu_before} before, "
        f"{int(pairs.never_crossed.sum())} never crossed"]
cnt = {}
for l in txt.splitlines()[2:8]:
    k, v = l.rsplit(None, 1)
    cnt[k.strip()] = int(v)
us_after = sum(v for k, v in cnt.items() if k.startswith("post"))
us_before = cnt.get("absorption", 0)
out.append(f"  United States, all sectors: {us_after} after the crossover, {us_before} before, {sum(cnt.values()) - us_after - us_before} not datable")
from scipy.stats import binomtest
a_, b_ = us_after + eu_after, us_before + eu_before
out.append(f"  pooled: {a_} after, {b_} before; share after {a_ / (a_ + b_):.2f}; one-sided binomial p={binomtest(a_, a_ + b_, 0.5, alternative='greater').pvalue:.4f}")
(D / "pooled_tests.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
