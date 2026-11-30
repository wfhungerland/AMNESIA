"""Panel review (Ritschl, Crafts): timing tests without the German case and without Britain's tariff of 1932.

Same window test (one-sided binomial) and placebo (milestones shifted by -10..+10 years, 10,000 draws) as in
tests_sequence.py, for four samples of the core responses (the last drops milestones of grade C in data/milestone_quality.csv). Also the share of all responses after the milestone.
Output: data/tests_timing_sample.txt
"""
from math import comb
from pathlib import Path
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
e = pd.read_csv(D / "ds1_events.csv")
e = e[e.case != "JPGB"].copy()
e["binding"] = e.type.str.startswith("binding") | (e.type == "denial")
rng = np.random.default_rng(20261130)
out = []


def window(lag):
    return int(((lag >= -10) & (lag <= -1)).sum()), int(((lag >= 0) & (lag <= 9)).sum())


def binom_p(k, n):
    return sum(comb(n, i) for i in range(k + 1)) / 2 ** n


Q = pd.read_csv(D / "milestone_quality.csv").set_index("milestone_id").grade
e["grade"] = e.sector_milestone.map(Q)
for name, S in [("all core responses", e), ("without Germany", e[e.case != "DE"]),
                ("milestones of grade A or B only (data/milestone_quality.csv)", e[e.grade.isin(["A", "B"])]),
                ("without the British tariff of 1932 (R-DE-06)", e[e.response_id != "R-DE-06"])]:
    for label, sub in [("all", S), ("binding", S[S.binding])]:
        pre, post = window(sub.lag_years)
        ms = sub.sector_milestone.unique()
        st = []
        for _ in range(10000):
            sh = dict(zip(ms, rng.integers(-10, 11, len(ms))))
            a, b = window(sub.lag_years - sub.sector_milestone.map(sh))
            st.append(b / (a + b) if a + b else np.nan)
        obs = post / (pre + post)
        out.append(f"{name}, {label}: N={len(sub)}, after milestone {int((sub.lag_years >= 0).sum())} of {len(sub)}; "
                   f"window {pre} before / {post} after, binomial p={binom_p(pre, pre + post):.4f}; "
                   f"placebo p={np.nanmean(np.array(st) >= obs):.4f}")
(D / "tests_timing_sample.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
