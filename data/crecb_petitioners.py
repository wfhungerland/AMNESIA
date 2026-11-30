"""Panel review (Berghoff): who organised? Petitioners in American antidumping cases, by displaced sector.

Source: Temporary Trade Barriers Database, Global Antidumping Database, United States (data/raw/ttbd/gad/GAD/GAD-USA.xls):
cases, HS product codes and domestic petitioning firms, unions and associations. Cases initiated 1980-1999 against any
country are mapped to SITC Rev. 1 groups through their HS six-digit codes (WITS HS-SITC concordance) and to the
displaced sectors of the Congressional test (Table 6; crec_filter.jp_fine_of, crecb_korea.kr_of). For each sector the
script counts cases and distinct petitioners, and marks sectors in which a labour union or a trade association
petitioned. Sectors that later drew a broad measure are compared with those that did not (exact one-sided
permutation test on log(1 + distinct petitioners)). The cases begin in 1980, after most Japanese crossovers, so this
measures the organisation of the industry, not its organisation before displacement. Names are standardised\n(punctuation and legal forms removed); petitioners before the sector's first broad measure are counted separately.
Output: data/crecb_petitioners.txt, data/crecb_petitioners.csv
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
import crecb_korea as K  # noqa: E402
from crec_filter import jp_fine_of  # noqa: E402
from crec_stats import perm_p  # noqa: E402

X = pd.read_excel(D / "raw/ttbd/gad/GAD/GAD-USA.xls", sheet_name=None)
M, Pr, F = X["AD-USA-Master"], X["AD-USA-Products"], X["AD-USA-Domestic-Firms"]
M["year"] = pd.to_datetime(M.INIT_DATE, errors="coerce").dt.year
cases = M[M.year.between(1980, 1999)].CASE_ID.unique()
w1 = pd.read_csv(D / "raw/wits/H0_S1/JobID-9_Concordance_H0_to_S1.CSV", dtype=str, encoding="latin1").iloc[:, [0, 2]]
w1.columns = ["hs6", "s1"]
s1 = w1.assign(g=w1.s1.str[:3]).groupby("hs6").g.first()
Pr = Pr[Pr.CASE_ID.isin(cases)].copy()
Pr["hs6"] = Pr.HS_CODE.astype(str).str.replace(r"\D", "", regex=True).str[:6]
Pr["code"] = Pr.hs6.map(s1)
Pr = Pr.dropna(subset=["code"])[["CASE_ID", "code"]].drop_duplicates()
UNION = re.compile(r"union|workers|steelworkers|machinists|afl-cio|\bwor?kers\b|brotherhood|teamsters|uaw|usw", re.I)
ASSOC = re.compile(r"association|council|coalition|committee|institute|federation|alliance|ad hoc", re.I)
F = F[F.CASE_ID.isin(cases)].copy()
F["firm"] = F.D_FIRM.fillna("").astype(str).str.strip().str.lower()
F = F[F.firm != ""]
# standardise names: punctuation, legal forms and articles removed, so that variant spellings of one firm count once
STOP = r"\b(the|inc|incorporated|corp|corporation|co|company|companies|ltd|limited|llc|lp|l p|plc|and|of)\b"
F["firm"] = (F.firm.str.replace(r"[^a-z0-9 ]", " ", regex=True).str.replace(STOP, " ", regex=True)
             .str.replace(r"\s+", " ", regex=True).str.strip())
F = F.merge(M[["CASE_ID", "year"]], on="CASE_ID")
rows = []
for ch, tab in (("JP", pd.read_csv(D / "ds1_crecb_test.csv")), ("KR", pd.read_csv(D / "ds1_kr_test.csv"))):
    sec_of = (lambda c: jp_fine_of(c)) if ch == "JP" else (lambda c: K.kr_of("s1", c))
    Pr[f"sec_{ch}"] = Pr.code.map(sec_of)
    for _, r in tab.iterrows():
        cs = Pr[Pr[f"sec_{ch}"] == r.sector].CASE_ID.unique()
        fs = F[F.CASE_ID.isin(cs)].firm
        first = r.measure_first_year if r.measure else np.inf
        fs_pre = F[F.CASE_ID.isin(cs) & (F.year < first)].firm
        rows.append({"challenger": ch, "sector": r.sector, "measure": bool(r.measure), "ad_cases_1980_1999": len(cs),
                     "petitioners": fs.nunique(), "petitioners_before_measure": fs_pre.nunique(), "union": bool(fs.map(lambda x: bool(UNION.search(x))).any()),
                     "association": bool(fs.map(lambda x: bool(ASSOC.search(x))).any())})
R = pd.DataFrame(rows)
R.to_csv(D / "crecb_petitioners.csv", index=False)
out = [f"US antidumping cases initiated 1980-1999: {len(cases)}; with HS codes mapped to SITC Rev. 1: {Pr.CASE_ID.nunique()}",
       R.to_string(index=False)]
for ch in ("JP", "KR"):
    z = R if ch is None else R[R.challenger == ch]
    obs, p, k, n0 = perm_p(np.log1p(z.petitioners), z.measure)
    out.append(f"{ch or 'JP and KR'}: distinct petitioners, mean with measure {z[z.measure].petitioners.mean():.1f} (n={k}), "
               f"without {z[~z.measure].petitioners.mean():.1f} (n={n0}); exact one-sided permutation p={p:.3f}; "
               f"union petitioned in {z[z.measure].union.mean():.0%} / {z[~z.measure].union.mean():.0%}; "
               f"association in {z[z.measure].association.mean():.0%} / {z[~z.measure].association.mean():.0%}")
    zz = z.copy()
    out.append(f"    {ch}: petitioners before the sector's first broad measure only: with measure "
               f"{zz[zz.measure].petitioners_before_measure.tolist()} ({', '.join(zz[zz.measure].sector)}), "
               f"without mean {zz[~zz.measure].petitioners_before_measure.mean():.1f}")
(D / "crecb_petitioners.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
