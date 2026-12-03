"""Candidate summary figures (drafts). Output to the folder given as first argument.

B  fig_ladder:  four episodes, breadth of displacement (top) and the rungs reached (bottom), calendar time.
C  fig_timing:  relative position of the challenger around the start year of each broad measure, US and EC.
D  fig_breadth_reach: peak share displaced against the broadest rung aimed at each of ten challengers.
"""
import contextlib
import io
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import D, INK, MUTED, GRID, SOFT, BLUE, ORANGE, AQUA, YELLOW, GRAY, RAMP, tidy, title, note  # noqa: E402

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
OUT.mkdir(parents=True, exist_ok=True)


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}")
    plt.close(fig)


ev = pd.read_csv(D / "ds1_events.csv")
ms = pd.read_csv(D / "ds1_milestones.csv")
reg = pd.read_csv(D / "broad_register.csv", dtype=str)
reg["year"] = reg.year.astype(int)
reg["reach"] = reg.reach.astype(int)
reg["textile"] = reg.codes_s1.fillna("").apply(lambda c: bool(c) and all(k[:2] in ("65", "84") for k in c.split(";")))
eur = pd.read_csv(D / "eu_register.csv")
ttb = pd.read_csv(D / "ds1_registers.csv")
adj = pd.read_csv(D / "us_ad_japan_1955_1979.csv")
br = pd.read_csv(D / "cases_breadth.csv")
tz = pd.read_csv(D / "tyszynski_1951_selected.csv")

# ---------------------------------------------------------------- B: the ladder over catch-up
EP = [("DE", "Germany vs Britain", 1860, 1936), ("JP", "Japan vs US", 1950, 1995),
      ("KR", "Korea vs US, Japan", 1960, 2024), ("CN", "China vs US, EU", 1978, 2025)]
LANES = {1: "Words and\ninvestigations\n(IR 1-2)", 2: "Product duties\n(IR 3)", 3: "Sectoral limits\n(IR 4)",
         4: "Whole economy,\ntechnology\n(IR 5)"}


def breadth(case):
    if case == "DE":  # lower bound from the four Tyszynski groups available (Britain's exports in groups Germany led)
        rows = []
        for y in (1899, 1913):
            t = tz[(tz.year == y) & (tz.group != "total")]
            tot = tz[(tz.year == y) & (tz.group == "total")].GBR.iloc[0]
            rows.append((y, 100 * t[t.DEU > t.GBR].GBR.sum() / tot))
        return pd.DataFrame(rows, columns=["year", "share"])
    b = br[(br.challenger == case) & (((br.data == "s1") & (br.year <= 1991)) | ((br.data == "s3") & br.year.between(1992, 2007))
           | ((br.data == "hs4") & (br.year >= 2008)))].sort_values("year")
    return pd.DataFrame({"year": b.year, "share": 100 * b.us_exports_share_overtaken})


def lane_of(ir):
    return 1 if ir <= 2 else ir - 1


fig = plt.figure(figsize=(7.4, 4.6))
spans = [e[3] - e[2] for e in EP]
gs = fig.add_gridspec(2, 4, width_ratios=spans, height_ratios=[1, 1.35], hspace=0.12, wspace=0.14)
for k, (case, name, y0, y1) in enumerate(EP):
    a, b = fig.add_subplot(gs[0, k]), fig.add_subplot(gs[1, k])
    s = breadth(case)
    if case == "DE":
        a.plot(s.year, s.share, "o", ms=5, color=BLUE, mec="white", mew=0.8)
        note(a, 1862, 30, "1899 and 1913 only;\nfour groups, lower bound", fontsize=6.3)
    else:
        a.plot(s.year, s.share, color=BLUE, lw=1.6)
    a.set_xlim(y0, y1)
    a.set_ylim(0, 60)
    tidy(a)
    a.set_xticklabels([])
    a.set_title(name, loc="left", fontsize=8.2, fontweight="semibold", color=INK, pad=6)
    if k == 0:
        a.set_ylabel("Incumbent's exports\nin groups overtaken (%)", fontsize=7.5)
    else:
        a.set_yticklabels([])
    # milestones
    for y in ms[ms.case == case].year:
        for ax in (a, b):
            ax.axvline(y, color=GRAY, lw=0.6, ls=(0, (2, 2)), zorder=0)
    # lanes
    for l in LANES:
        b.axhline(l, color=GRID, lw=0.7, zorder=0)
    # product duties: case counts per year, as ticks whose height scales with the count
    if case == "JP":
        cnt = adj.assign(y=adj.ltfv_year.fillna(adj.complaint_year)).dropna(subset=["y"]).groupby("y").size()
        cnt = cnt.add(ttb[ttb.case == "JP"].groupby("init_year").size(), fill_value=0)
    elif case in ("KR", "CN"):
        cnt = ttb[ttb.case == case].groupby("init_year").size()
    else:
        cnt = pd.Series(dtype=float)
    for y, n in cnt.items():
        h = 0.42 * min(n, 40) / 40 + 0.05
        b.plot([y, y], [2 - h, 2 + h], color=RAMP[2], lw=1.1, solid_capstyle="butt", zorder=2)
    # core responses
    e = ev[(ev.case == case)]
    for _, r in e.iterrows():
        b.plot(r.year, lane_of(r.reach_coder1), "o", ms=4.2, color=RAMP[min(r.reach_coder1, 5) - 1],
               mec=INK, mew=0.5, zorder=4)
    # register of broad US measures
    if case != "DE":
        rr = reg[reg.target.str.split(";").apply(lambda t: case in t) & (reg.reach >= 4)]
        for _, r in rr.iterrows():
            fc = "white" if r.textile else RAMP[r.reach - 1]
            b.plot(r.year, lane_of(r.reach), "D", ms=3.8, color=fc, mec=RAMP[r.reach - 1] if r.textile else INK,
                   mew=0.7, zorder=3)
    b.set_xlim(y0, y1)
    b.set_ylim(0.4, 4.6)
    tidy(b, grid=None)
    b.set_yticks(list(LANES))
    if k == 0:
        b.set_yticklabels(list(LANES.values()), fontsize=6.8, color=INK)
    else:
        b.set_yticklabels([])
    step = 20
    b.set_xticks(range((y0 // step + 1) * step, y1 + 1, step))
    a.set_xticks(b.get_xticks())
handles = [Line2D([], [], color=BLUE, lw=1.6, label="share of the incumbent's manufactured exports in groups the challenger leads"),
           Line2D([], [], color=RAMP[2], lw=1.2, label="antidumping and countervailing cases (height = number per year)"),
           Line2D([], [], marker="o", ls="", color=RAMP[3], mec=INK, mew=0.5, ms=4.5, label="coded response"),
           Line2D([], [], marker="D", ls="", color=RAMP[3], mec=INK, mew=0.7, ms=4, label="register measure"),
           Line2D([], [], marker="D", ls="", color="white", mec=RAMP[3], mew=0.7, ms=4, label="register measure, textiles"),
           Line2D([], [], color=GRAY, lw=0.8, ls=(0, (2, 2)), label="displacement milestones")]
fig.legend(handles=handles, loc="lower center", ncol=2, fontsize=6.8, bbox_to_anchor=(0.5, -0.12), handlelength=1.6)
save(fig, "candB_ladder")

# ---------------------------------------------------------------- C: timing of broad measures in event time
with contextlib.redirect_stdout(io.StringIO()):
    import importlib.util
    spec = importlib.util.spec_from_file_location("pt", D / "pooled_tests.py")
    # run only the data part of pooled_tests: exec up to the first test loop
    src = (D / "pooled_tests.py").read_text().split("lab = {")[0]
    ns = {"__file__": str(D / "pooled_tests.py")}
    sys.path.insert(0, str(D))
    exec(compile(src, "pooled_tests_data", "exec"), ns)
U, E, ureg, ereg, UG = ns["U"], ns["E"], ns["ureg"], ns["ereg"], ns["UG"]
us_cov, eu_cov = (lambda r, t, c: t in r.target.split(";") and ns["us_covers"](r, "s1", c)), ns["eu_covers"]


def paths(P, reg_, idcol, cov, skip):
    Z = P.set_index(["challenger", "code", "year"]).lr
    res = []
    for _, r in reg_.iterrows():
        if r[idcol] in skip:
            continue
        for t in str(r.target).split(";"):
            if t not in ("JP", "KR", "CN"):
                continue
            grp = [c for c in P[P.challenger == t].code.unique() if cov(r, t, c)]
            if not grp:
                continue
            y0 = int(float(r.year))
            v = np.array([np.nanmean([Z.get((t, c, y0 + k), np.nan) for c in grp]) for k in range(-10, 11)])
            if np.isnan(v[10]):
                continue
            res.append((r[idcol], t, v - np.nanmean(v)))
    return res


pu, pe = paths(U, ureg, "instrument_id", us_cov, UG), paths(E, ereg, "eu_id", eu_cov, set())
K = np.arange(-10, 11)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
for rows, col, lab in ((pu, BLUE, "United States, 12 measures against Japan and Korea"),
                       (pe, ORANGE, "European Community, 6 measures against Japan, Korea and China")):
    M = np.array([v for _, _, v in rows])
    for v in M:
        ax.plot(K, v, color=col, lw=0.6, alpha=0.25)
    ax.plot(K, np.nanmean(M, 0), color=col, lw=2.2, label=lab)
ax.axvline(0, color=INK, lw=0.9)
ax.axhline(0, color=GRAY, lw=0.7)
note(ax, 0.3, 1.45, "start of the measure", color=INK)
ax.set_xlim(-10, 10)
ax.set_xticks(range(-10, 11, 2))
ax.set_ylim(-2.2, 1.6)
ax.set_xlabel("Years from the start of the broad measure")
ax.set_ylabel("Challenger's exports relative to the\nincumbent's, log points (unit mean = 0)")
tidy(ax)
ax.legend(loc="lower right", fontsize=7)
title(ax, "Broad measures start once the challenger's relative position has risen")
save(fig, "candC_timing")

# ---------------------------------------------------------------- D: breadth against reach, ten challengers
NAME = {"JP": "Japan", "CN": "China", "KR": "Korea", "TW": "Taiwan", "BR": "Brazil", "MX": "Mexico", "VN": "Vietnam",
        "MY": "Malaysia", "HK": "Hong Kong", "TH": "Thailand"}
peak = br.groupby("challenger").us_exports_share_overtaken.max() * 100
rung = {"JP": 4, "CN": 5, "KR": 4, "TW": 4, "BR": 4, "MX": 4, "VN": 0, "MY": 0, "HK": 0, "TH": 0}
fig, ax = plt.subplots(figsize=(6.2, 3.2))
for c, p in peak.items():
    y = {0: 1, 4: 2, 5: 3}[rung[c]]
    ax.plot(p, y, "o", ms=7, color=BLUE if rung[c] else GRAY, mec="white", mew=1, zorder=3)
    ax.annotate(NAME[c], (p, y), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=7, color=INK)
ax.set_xscale("log")
ax.set_xlim(0.8, 80)
ax.set_xticks([1, 2, 5, 10, 20, 50])
ax.set_xticklabels(["1", "2", "5", "10", "20", "50"])
ax.set_yticks([1, 2, 3])
ax.set_yticklabels(["none", "sectoral limits", "tariff on every group"])
ax.set_ylim(0.5, 3.6)
ax.set_xlabel("Peak share of American manufactured exports in groups the challenger leads (%, log scale)")
tidy(ax, grid="x")
title(ax, "The broader the displacement, the broader the response")
save(fig, "candD_breadth_reach")
print("done")
