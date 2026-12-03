"""Two summary figures, designed to be read without the paper.

fig_ladder: four episodes. Top: how much of the leader's exports the challenger had overtaken.
            Bottom: what the leader did, from speeches to tariffs on all goods, with key measures named.
fig_timing: the challenger's export position around the start of each sectoral limit (US and EC).
Output: folder given as first argument (default: this folder).
"""
import contextlib
import io
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import D, INK, MUTED, GRID, BLUE, ORANGE, GRAY, RAMP, tidy  # noqa: E402

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)
DARK, MID, LIGHT = "#174b8c", "#2f74c8", "#8fbcec"


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}")
    plt.close(fig)


# ============================================================ the ladder
ev = pd.read_csv(D / "ds1_events.csv")
ms = pd.read_csv(D / "ds1_milestones.csv")
reg = pd.read_csv(D / "broad_register.csv", dtype=str)
reg["year"], reg["reach"] = reg.year.astype(int), reg.reach.astype(int)
reg["textile"] = reg.codes_s1.fillna("").apply(lambda c: bool(c) and all(k[:2] in ("65", "84") for k in c.split(";")))
ttb = pd.read_csv(D / "ds1_registers.csv")
adj = pd.read_csv(D / "us_ad_japan_1955_1979.csv")
br = pd.read_csv(D / "cases_breadth.csv")
br = br[((br.data == "s1") & (br.year <= 1991)) | ((br.data == "s3") & br.year.between(1992, 2007)) | ((br.data == "hs4") & (br.year >= 2008))]
tz = pd.read_csv(D / "tyszynski_1951_selected.csv")
TEXTILE_EVENTS = {"R-JP-09", "R-JP-10"}

EP = [("DE", "Germany vs Britain", 1865, 1936), ("JP", "Japan vs US", 1950, 1995),
      ("KR", "Korea vs US, Japan", 1960, 2024), ("CN", "China vs US, EU", 1978, 2025)]
LANE = {1: "Speeches,\ninquiries,\ncomplaints", 2: "Duties and rules\non single products", 3: "Limits on a\nwhole sector",
        4: "Tariffs on all\ngoods, technology\nbans"}
# key measures named in the figure: (case, year, lane, text, ha, dy)
NAMES = [("DE", 1887, 2, "origin\nmarks 1887", "center", 0.2), ("DE", 1902, 3, "sugar 1902", "center", 0.2),
         ("DE", 1932, 4, "general\ntariff 1932", "right", 0.2),
         ("JP", 1957, 3, "cotton\n1957", "center", 0.2), ("JP", 1969, 3, "steel\n1969", "center", 0.55),
         ("JP", 1981, 3, "cars\n1981", "center", 0.55),
         ("JP", 1986, 3, "chips\n1986", "center", 0.2),
         ("KR", 1977, 3, "footwear\n1977", "center", 0.2), ("KR", 1984, 3, "steel\n1984", "center", 0.55),
         ("CN", 1987, 3, "steel,\ntungsten 1987", "center", 0.2),
         ("CN", 2018, 4, "tariffs on all goods 2018,\nHuawei 2019, chips 2022", "right", 0.2)]


def lane(ir):
    return 1 if ir <= 2 else ir - 1


fig = plt.figure(figsize=(7.4, 5.0))
gs = fig.add_gridspec(2, 4, width_ratios=[e[3] - e[2] for e in EP], height_ratios=[0.8, 1.5], hspace=0.16, wspace=0.16)
for k, (case, name, y0, y1) in enumerate(EP):
    a, b = fig.add_subplot(gs[0, k]), fig.add_subplot(gs[1, k])
    for ax in (a, b):
        ax.set_xlim(y0, y1)
        for y in ms[ms.case == case].year:
            ax.axvline(y, color=GRAY, lw=0.6, ls=(0, (1.5, 2)), zorder=0)
    # --- top: breadth of displacement
    if case == "DE":
        rows = []
        for y in (1899, 1913):
            t, tot = tz[(tz.year == y) & (tz.group != "total")], tz[(tz.year == y) & (tz.group == "total")].GBR.iloc[0]
            rows.append((y, 100 * t[t.DEU > t.GBR].GBR.sum() / tot))
        for y, v in rows:
            a.plot(y, v, "o", ms=4.5, color=BLUE, mec="white", mew=0.8)
            a.text(y, v + 6, str(y), ha="center", fontsize=6.3, color=MUTED)
        a.text(1913, 33, "four product\ngroups only", ha="center", fontsize=6.2, color=MUTED)
    else:
        s = br[br.challenger == case].sort_values("year")
        a.plot(s.year, 100 * s.us_exports_share_overtaken, color=BLUE, lw=1.6)
        last = s.iloc[-1]
        a.text(last.year, 100 * last.us_exports_share_overtaken + 5, f"{100 * last.us_exports_share_overtaken:.0f}%",
               ha="center", fontsize=6.5, color=BLUE, fontweight="semibold")
    a.set_ylim(0, 62)
    a.set_yticks([0, 20, 40, 60])
    tidy(a)
    a.set_xticklabels([])
    a.tick_params(axis="x", length=0)
    a.set_title(name, loc="left", fontsize=7.8, fontweight="semibold", color=INK, pad=3)
    if k:
        a.set_yticklabels([])
    else:
        a.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    # --- bottom: the ladder
    for l in LANE:
        b.axhline(l, color=GRID, lw=0.7, zorder=0)
    if case == "JP":
        cnt = adj.assign(y=adj.ltfv_year.fillna(adj.complaint_year)).dropna(subset=["y"]).groupby("y").size()
        cnt = cnt.add(ttb[ttb.case == "JP"].groupby("init_year").size(), fill_value=0)
    elif case in ("KR", "CN"):
        cnt = ttb[ttb.case == case].groupby("init_year").size()
    else:
        cnt = pd.Series(dtype=float)
    for y, n in cnt.items():
        h = 0.36 * min(n, 40) / 40 + 0.04
        b.plot([y, y], [2 - h, 2 + h], color=LIGHT, lw=1.0, solid_capstyle="butt", zorder=1)
    pts = [(r.year, lane(r.reach_coder1), r.response_id in TEXTILE_EVENTS) for r in ev[ev.case == case].itertuples()]
    if case != "DE":
        rr = reg[reg.target.str.split(";").apply(lambda t: case in t) & (reg.reach >= 4)]
        pts += [(r.year, lane(r.reach), r.textile) for r in rr.itertuples()]
    for y, l, tex in set(pts):
        col = [MID, MID, MID, DARK][l - 1] if l > 1 else LIGHT
        b.plot(y, l, "o", ms=4.6, mfc="white" if tex else col, mec=col if tex else "white",
               mew=1.0 if tex else 0.6, zorder=4)
    for c, y, l, txt, ha, dy in NAMES:
        if c == case:
            b.text(y + (0.6 if ha == "right" else 0), l + dy, txt, ha=ha, va="bottom" if dy > 0 else "top",
                   fontsize=6.2, color=INK, linespacing=1.0)
    b.set_ylim(0.45, 4.75)
    tidy(b, grid=None)
    b.set_yticks(list(LANE))
    b.set_yticklabels(list(LANE.values()) if k == 0 else [], fontsize=6.6, color=INK, linespacing=1.0)
    b.set_xticks(range((y0 // 20 + 1) * 20, y1 + 1, 20))
    # direct labels, each once
    if case == "DE":
        a.text(1866, 54, "dotted lines: years in which the\nchallenger first leads a sector", fontsize=6.2, color=MUTED, va="top")
    if case == "KR":
        b.text(1961, 2.62, "open circles:\ntextile quotas", fontsize=6.2, color=MUTED, va="top")
    if case == "CN":
        b.text(1979, 1.55, "each bar: antidumping\ncases in one year", fontsize=6.2, color=MUTED, va="top")
fig.subplots_adjust(top=0.83)
fig.canvas.draw()
pa, pb = fig.axes[0].get_position(), fig.axes[1].get_position()
fig.text(pa.x0, 0.985, "As challengers took more of the leader's export markets, the leader moved from speeches and single-product\n"
         "duties to limits on whole sectors, and to tariffs on all goods only when much of its economy was overtaken",
         fontsize=8.6, fontweight="semibold", color=INK, va="top")
fig.text(pa.x0, pa.y1 + 0.045, "How much of the leader's manufactured exports lay in product groups where the challenger now exported more",
         fontsize=7.2, color=MUTED, va="bottom")
fig.text(pb.x0, pb.y1 + 0.012, "What the leader did, from mild to severe (each dot one measure)", fontsize=7.2, color=MUTED, va="bottom")
save(fig, "fig_ladder")

# ============================================================ timing in event time
src = (D / "pooled_tests.py").read_text().split("lab = {")[0]
ns = {"__file__": str(D / "pooled_tests.py")}
sys.path.insert(0, str(D))
with contextlib.redirect_stdout(io.StringIO()):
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
            if not np.isnan(v[10]):
                res.append(v - v[10])  # relative to the start year
    return np.array(res)


K = np.arange(-10, 11)
pu, pe = paths(U, ureg, "instrument_id", us_cov, UG), paths(E, ereg, "eu_id", eu_cov, set())
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for M, col, lab, dy in ((pu, BLUE, "United States:\n12 limits on Japan, Korea", -0.02),
                        (pe, ORANGE, "European Community:\n6 limits on Japan,\nKorea, China", 0.0)):
    for v in M:
        ax.plot(K, np.exp(v), color=col, lw=0.5, alpha=0.15)
    m = np.exp(np.nanmean(M, 0))
    ax.plot(K, m, color=col, lw=2.2)
    ax.text(10.3, m[-1] * np.exp(dy), lab, color=col, fontsize=7.2, fontweight="semibold", va="center", linespacing=1.05)
    print(lab.split(":")[0], "mean ratio relative to start year: -10", round(m[0], 2), "-5", round(m[5], 2), "+5", round(m[15], 2))
ax.set_yscale("log")
ax.set_ylim(0.15, 2.6)
ax.set_yticks([0.25, 0.5, 1, 2])
ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: {0.25: "¼", 0.5: "½", 1: "1", 2: "2"}.get(v, "")))
ax.yaxis.set_minor_locator(mt.NullLocator())
ax.axvline(0, color=INK, lw=0.9)
ax.text(0.25, 2.45, "the limit starts", fontsize=7.2, color=INK, va="top")
ax.text(-9.8, 2.45, "thin lines: one limit each", fontsize=6.6, color=MUTED, va="top")
ax.set_xlim(-10, 10)
ax.set_xticks(range(-10, 11, 5))
ax.set_xticklabels(["10 years\nbefore", "5", "start", "5", "10 years\nafter"])
ax.set_ylabel("Challenger's exports relative to the leader's\nin the products concerned (start year = 1)", fontsize=7.6)
tidy(ax)
ax.set_title("Leaders limited a sector after the challenger's exports had grown more than fourfold relative to their own",
             loc="left", fontsize=8.6, fontweight="semibold", color=INK, pad=8)
fig.subplots_adjust(right=0.78)
save(fig, "fig_timing")
print("done")
