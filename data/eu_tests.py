"""EU register: does the EC-12 climb the same ladder? Tests on two markets.

Data: data/eu_register.csv (broad entries, IR 4-5, outside textiles, dated), data/eu_series.csv (challenger world
exports x_ch and extra-EC exports of the EC-12 x_ec, SITC Rev. 1), data/eu_crossovers.csv (world-market crossover),
data/raw/comtrade_ch_to_ec12_s1_ag3.csv (challenger exports to the EC-12: import pressure in the EC market, m_ec).
Challengers: Japan and Korea 1962-1999, China 1984-1999 (exports to the EC are reported from 1984).
(a) Pairs of measure and target group: start after the world-market crossover? Did imports into the EC rise in the
    four years before the start?
(b) Panel of groups at risk until their first start, Poisson with year x challenger effects: world crossover, log export
    ratio, log imports into the EC and their four-year change; one-sided p from a wild score bootstrap (Webb weights,
    9,999 draws) with SITC divisions as clusters.
(c) Measure-level placebo: mean log export ratio and mean four-year import growth of the covered groups in the start
    year, against the same with the start year shifted by -10..+10 (0 excluded), 10,000 draws.
Output: data/eu_tests.txt, data/eu_pairs.csv
"""
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import patsy
import statsmodels.api as sm

warnings.filterwarnings("ignore")
D = Path(__file__).resolve().parent
EC = {280, 276, 250, 251, 380, 381, 528, 58, 56, 442, 826, 208, 372, 300, 724, 620}
REP = {392: "JP", 410: "KR", 156: "CN"}
TEXTILE = ("65", "84")
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
out = []

R = pd.read_csv(D / "eu_register.csv", dtype={"codes_s1": str})
R = R[(R.reach >= 4) & ~R.textile & R.year.notna()].copy()
R["year"] = R.year.astype(int)
S = pd.read_csv(D / "eu_series.csv", dtype={"code": str})
X = pd.read_csv(D / "eu_crossovers.csv", dtype={"code": str})
M = pd.read_csv(D / "raw/comtrade_ch_to_ec12_s1_ag3.csv", dtype={"sitc3": str})
M = M[M.partner.isin(EC) & (M.sitc3.str.len() == 3)]
M = M.assign(challenger=M.reporter.map(REP)).groupby(["challenger", "sitc3", "year"]).value.sum().rename("m_ec").reset_index()
P = S.merge(M.rename(columns={"sitc3": "code"}), on=["challenger", "code", "year"], how="left")
P = P[~P.code.str[:2].isin(TEXTILE)]
P = P[(P.challenger != "CN") | (P.year >= 1984)]
P = P[P.groupby(["challenger", "code"]).x_ch.transform("max") >= 5e7]
P = P.merge(X[["challenger", "code", "crossover_year"]], on=["challenger", "code"], how="left").sort_values(["challenger", "code", "year"])
P["post"] = (P.year >= P.crossover_year).astype(int)
P["lr"] = np.clip(np.log((P.x_ch + 1e5) / (P.x_ec + 1e5)), -5, 5)
P["lx_ch"], P["lm_ec"] = np.log1p(P.x_ch / 1e6), np.log1p(P.m_ec.fillna(0) / 1e6)
P["d4_lm_ec"] = P.groupby(["challenger", "code"]).lm_ec.diff(4)


def covers(r, ch, code):
    return ch in r.target.split(";") and any(code.startswith(k) for k in r.codes_s1.split(";"))


hits = {}
for (ch, code) in P[["challenger", "code"]].drop_duplicates().itertuples(index=False):
    hits[(ch, code)] = sorted({(int(r.year), r.eu_id) for _, r in R.iterrows() if covers(r, ch, code)})
P["broad"] = [int(any(y == h for h, _ in hits[(c, g)])) for c, g, y in zip(P.challenger, P.code, P.year)]
P["at_risk"] = [int(not any(h < y for h, _ in hits[(c, g)])) for c, g, y in zip(P.challenger, P.code, P.year)]

# (a) pairs
pairs = []
for (ch, code), hs in hits.items():
    for y, mid in hs:
        z = P[(P.challenger == ch) & (P.code == code)].set_index("year")
        cy = z.crossover_year.iloc[0] if len(z) else np.nan
        g = z.lm_ec.get(y, np.nan) - z.lm_ec.get(y - 4, np.nan)
        pairs.append({"eu_id": mid, "challenger": ch, "code": code, "year": y, "crossover_year": cy,
                      "after_crossover": bool(cy <= y) if pd.notna(cy) else False, "never_crossed": pd.isna(cy),
                      "imports_rose_4y": bool(g > 0) if pd.notna(g) else None, "d4_log_imports": round(g, 2) if pd.notna(g) else None})
Q = pd.DataFrame(pairs)
Q.to_csv(D / "eu_pairs.csv", index=False)
out += ["(a) Pairs of broad EU measure and target group (outside textiles, dated)", Q.to_string(index=False),
        f"after the world crossover: {int(Q.after_crossover.sum())} of {len(Q)}; before: {int((~Q.after_crossover & ~Q.never_crossed).sum())}; "
        f"group never crossed: {int(Q.never_crossed.sum())}; imports into the EC rose in the four years before: "
        f"{int((Q.imports_rose_4y == True).sum())} of {int(Q.imports_rose_4y.notna().sum())}"]

# (b) panel
A = P[P.at_risk == 1].copy()
A["fe"] = (A.year.astype(str) + A.challenger).astype(object)
A["div"] = A.code.str[:2]


def wild(term, controls, df):
    df = df.dropna(subset=[term] + [c for c in controls.split(" + ") if c != "1"])
    df = df[df.groupby("fe").broad.transform("sum") > 0]
    y, Z = patsy.dmatrices(f"broad ~ {controls} + C(fe)", df, return_type="dataframe")
    x = df.loc[Z.index, term].to_numpy()
    m0 = sm.GLM(y, Z, family=sm.families.Poisson()).fit(maxiter=300)
    mu, u = m0.mu, y.to_numpy().ravel() - m0.mu
    coef = np.linalg.lstsq(Z.to_numpy() * np.sqrt(mu)[:, None], x * np.sqrt(mu), rcond=None)[0]
    xt = x - Z.to_numpy() @ coef
    s = pd.Series(xt * u).groupby(df.loc[Z.index, "div"].to_numpy()).sum().to_numpy()
    t0 = s.sum() / np.sqrt((s ** 2).sum())
    w = np.random.default_rng(20261130).choice(WEBB, size=(9999, len(s))) * s
    tb = w.sum(1) / np.sqrt((w ** 2).sum(1))
    full = sm.GLM(y, pd.concat([Z, df.loc[Z.index, [term]]], axis=1), family=sm.families.Poisson()).fit(maxiter=300)
    return full.params[term], t0, np.mean(tb >= t0), len(s), int(df.broad.sum()), len(df)


out += ["", f"(b) Panel: {A.groupby(['challenger', 'code']).ngroups} group series, {len(A)} group-years at risk, {int(A.broad.sum())} starts"]
pre, post = A[A.post == 0], A[A.post == 1]
out.append(f"    raw start rates per 100 group-years: before the crossover {100 * pre.broad.mean():.2f} ({int(pre.broad.sum())}), "
           f"after {100 * post.broad.mean():.2f} ({int(post.broad.sum())})")
for term, controls, lab in [("post", "1", "world crossover, raw"), ("post", "lx_ch + lm_ec", "world crossover, at given exports and EC imports"),
                            ("lr", "lx_ch + lm_ec", "log export ratio, at given exports and EC imports"),
                            ("lm_ec", "lx_ch", "log imports into the EC, at given challenger exports"),
                            ("d4_lm_ec", "lx_ch + lm_ec", "four-year change of log imports into the EC"),
                            ("lr", "lx_ch + lm_ec + d4_lm_ec", "log export ratio, with the import change")]:
    try:
        b, t0, p1, G, n, N = wild(term, controls, A)
        eff = f"rate ratio {np.exp(b):.2f}" if term == "post" else f"per doubling {np.expm1(b * np.log(2)):+.0%}"
        out.append(f"    {lab}: {eff}; score t={t0:.2f}; wild bootstrap one-sided p={p1:.3f} (G={G}, starts={n}, N={N})")
    except Exception as e:
        out.append(f"    {lab}: not estimable ({type(e).__name__})")

# (c) measure-level placebo
rng = np.random.default_rng(20261130)
out += ["", "(c) Measure-level placebo (each dated broad measure once, mean over covered groups)"]
for var, lab in (("lr", "log export ratio"), ("d4_lm_ec", "four-year change of log imports into the EC")):
    obs, sh = [], []
    for _, r in R.iterrows():
        grp = [(c, g) for (c, g) in hits if any(mid == r.eu_id for _, mid in hits[(c, g)])]
        if not grp:
            continue
        Z = P.set_index(["challenger", "code", "year"])[var]
        f = lambda y: np.nanmean([Z.get((c, g, y), np.nan) for c, g in grp])
        o = f(r.year)
        if np.isnan(o):
            continue
        obs.append(o)
        sh.append([f(r.year + k) for k in [k for k in range(-10, 11) if k]])
    obs, sh = np.array(obs), np.array(sh)
    draws = []
    for _ in range(10000):
        pick = [np.nan] * len(obs)
        for i, row in enumerate(sh):
            ok = row[~np.isnan(row)]
            pick[i] = rng.choice(ok) if len(ok) else np.nan
        draws.append(np.nanmean(pick))
    out.append(f"    {lab}: {len(obs)} measures; mean at the start {np.mean(obs):.2f}, shifted {np.nanmean(draws):.2f}; "
               f"one-sided p={np.mean(np.array(draws) >= np.mean(obs)):.3f}")
(D / "eu_tests.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
