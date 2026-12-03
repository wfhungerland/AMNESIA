"""Summary figures, designed to be read without the paper.

fig_ladder: four episodes. Top: how much of the leader's exports the challenger had overtaken.
            Bottom: what the leader did, from speeches to tariffs on all goods, with key measures and milestones named.
fig_rank:   for each broad American or European measure, how strong the challenger's position was in the start year,
            ranked among the 21 years around it.
fig_voice:  displaced sectors with and without a broad American measure, by congressional debate before displacement.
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
from style import D, INK, MUTED, GRID, BLUE, ORANGE, GRAY, tidy  # noqa: E402

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)
DARK, MID, LIGHT, TEX = "#174b8c", "#2f74c8", "#8fbcec", "#9aa5b1"


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}")
    plt.close(fig)


# ============================================================ 1. the ladder
ev = pd.read_csv(D / "ds1_events.csv")
ms = pd.read_csv(D / "ds1_milestones.csv")
reg = pd.read_csv(D / "broad_register.csv", dtype=str)
reg["year"], reg["reach"] = reg.year.astype(int), reg.reach.astype(int)
reg["textile"] = reg.codes_s1.fillna("").apply(lambda c: bool(c) and all(k[:2] in ("65", "84") for k in c.split(";")))
GLOBAL = {"B-02", "B-17", "B-19"}  # multilateral or global measures, not aimed at one challenger
ttb = pd.read_csv(D / "ds1_registers.csv")
adj = pd.read_csv(D / "us_ad_japan_1955_1979.csv")
br = pd.read_csv(D / "cases_breadth.csv")
br = br[((br.data == "s1") & (br.year <= 1991)) | ((br.data == "s3") & br.year.between(1992, 2007)) | ((br.data == "hs4") & (br.year >= 2008))]
TEXTILE_EVENTS = {"R-JP-09", "R-JP-10"}
INC = {"DE": "GB", "JP": "US", "KR": "US", "CN": "US"}
SHORT = {"synthetic dyes": "dyes", "steel": "steel", "electrical engineering": "electrical", "automobiles": "cars",
         "DRAM": "memory chips", "semiconductors overall": "chips", "shipbuilding": "ships", "manufacturing overall": "manuf.",
         "solar PV": "solar", "telecom equipment": "telecom", "electric vehicles": "EVs", "advanced logic chips": "adv. chips",
         "cotton textiles": "cotton", "colour television": "TVs", "beet sugar": "sugar"}

EP = [("DE", "Germany vs Britain", 1865, 1936), ("JP", "Japan vs US", 1950, 1995),
      ("KR", "Korea vs US", 1960, 2024), ("CN", "China vs US", 1978, 2025)]
# lanes, bottom to top
LANE = {1: "Speeches,\ninquiries", 2: "Duties or rules on\nsingle products", 3: "Textile quotas", 4: "Limits on a\nwhole sector",
        5: "Tariffs on all\ngoods, technology\nbans"}
# named measures: (case, year, lane, text, ha, dy)
NAMES = [("DE", 1887, 2, "origin marks 1887", "center", 0.22), ("DE", 1902, 4, "sugar 1902", "center", 0.22),
         ("JP", 1957, 3, "cotton 1957", "left", 0.22),
         ("JP", 1969, 4, "steel 1969", "right", 0.22), ("JP", 1981, 4, "cars\n1981", "center", 0.22),
         ("JP", 1987, 4, "chips\n1986", "left", 0.22),
         ("KR", 1963, 3, "first textile quota 1963", "left", 0.22),
         ("KR", 1977, 4, "footwear 1977", "right", 0.22), ("KR", 1984, 4, "steel 1984", "left", 0.22),
         ("CN", 1979, 3, "first textile quota 1979", "left", 0.22),
         ("CN", 1987, 4, "steel, tungsten 1987", "left", 0.22),
         ("CN", 2018, 5, "tariffs on all goods 2018,\nHuawei 2019, chips 2022", "right", 0.22)]


def lane(ir, textile=False):
    if textile:
        return 3
    return {1: 1, 2: 1, 3: 2, 4: 4, 5: 5}[ir]


fig = plt.figure(figsize=(7.4, 5.6))
gs = fig.add_gridspec(2, 4, width_ratios=[e[3] - e[2] for e in EP], height_ratios=[0.7, 1.9], hspace=0.2, wspace=0.16)
axes = []
for k, (case, name, y0, y1) in enumerate(EP):
    a, b = fig.add_subplot(gs[0, k]), fig.add_subplot(gs[1, k])
    axes.append((a, b))
    mm = ms[(ms.case == case) & ~ms.milestone_id.isin(["M-CN-EV-EU"])]
    for ax in (a, b):
        ax.set_xlim(y0, y1)
        for y in mm.year:
            ax.axvline(y, color=GRAY, lw=0.6, ls=(0, (1.5, 2)), zorder=0)
    # milestone names at the top of the lower panel, staggered when close
    groups = []
    for r in mm.sort_values("year").itertuples():
        if groups and r.year - groups[-1][-1][0] <= 2:
            groups[-1].append((r.year, SHORT.get(r.sector, r.sector)))
        else:
            groups.append([(r.year, SHORT.get(r.sector, r.sector))])
    for g in groups:
        x = np.mean([y for y, _ in g])
        b.text(x, 5.9, ", ".join(n for _, n in g), rotation=90, ha="center", va="bottom", fontsize=5.6,
               color=MUTED, bbox=dict(fc="white", ec="none", pad=0.4))
    # --- top: breadth of displacement
    if case == "DE":
        a.text(y0 + 2, 50, "Only benchmark data:\nin 1913 Germany led in\ngroups holding at least\n15% of British exports",
               fontsize=6.3, color=MUTED, va="top", linespacing=1.1)
    else:
        s = br[br.challenger == case].sort_values("year")
        a.plot(s.year, 100 * s.us_exports_share_overtaken, color=BLUE, lw=1.6)
        lr = s.iloc[-1]
        a.text(lr.year, 100 * lr.us_exports_share_overtaken + 5, f"{100 * lr.us_exports_share_overtaken:.0f}%",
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
        cnt = cnt.add(ttb[(ttb.case == "JP") & (ttb.incumbent == "US")].groupby("init_year").size(), fill_value=0)
        b.text(1979, 1.55, "data source\nchanges 1979", fontsize=5.4, color=MUTED, ha="center", va="top", linespacing=1.0)
    elif case in ("KR", "CN"):
        cnt = ttb[(ttb.case == case) & (ttb.incumbent == "US")].groupby("init_year").size()
    else:
        cnt = pd.Series(dtype=float)
    for y, n in cnt.items():
        h = 0.36 * min(n, 30) / 30 + 0.04
        b.plot([y, y], [2 - h, 2 + h], color=LIGHT, lw=1.0, solid_capstyle="butt", zorder=1)
    pts = set()
    for r in ev[(ev.case == case) & (ev.incumbent == INC[case])].itertuples():
        pts.add((r.year, lane(r.reach_coder1, r.response_id in TEXTILE_EVENTS), r.response_id == "R-DE-06"))
    if case != "DE":
        rr = reg[reg.target.str.split(";").apply(lambda t: case in t) & (reg.reach >= 4) & ~reg.instrument_id.isin(GLOBAL)]
        pts |= {(r.year, lane(r.reach, r.textile), False) for r in rr.itertuples()}
    for y, l, grey in pts:
        col = {1: LIGHT, 2: MID, 3: TEX, 4: MID, 5: DARK}[l]
        if grey:
            b.plot(y, l, "o", ms=4.6, mfc="white", mec=TEX, mew=1.0, zorder=4)
        else:
            b.plot(y, l, "o", ms=4.6, color=col, mec="white", mew=0.6, zorder=4)
    for c, y, l, txt, ha, dy in NAMES:
        if c == case:
            b.text(y + (0.6 if ha == "right" else -0.4 if ha == "left" else 0), l + dy, txt, ha=ha, va="bottom",
                   fontsize=6.0, color=INK, linespacing=1.0)
    if case == "DE":
        b.text(1931.5, 5.22, "general tariff 1932,\nnot aimed at Germany", ha="right", va="bottom", fontsize=6.0, color=MUTED,
               linespacing=1.0)
    b.set_ylim(0.45, 7.9)
    tidy(b, grid=None)
    b.set_yticks(list(LANE))
    b.set_yticklabels(list(LANE.values()) if k == 0 else [], fontsize=6.5, color=INK, linespacing=1.0)
    b.set_xticks(range((y0 // 20 + 1) * 20, y1 + 1, 20))
    if case == "CN":
        b.text(1979, 1.6, "each bar: antidumping\ncases in one year", fontsize=6.0, color=MUTED, va="top")
    if case == "DE":
        b.text(1866, 3.0, "dotted lines: the challenger\nfirst leads in the sector named", fontsize=6.0, color=MUTED, va="center")
fig.subplots_adjust(top=0.84)
fig.canvas.draw()
pa, pb = axes[0][0].get_position(), axes[0][1].get_position()
fig.text(pa.x0, 0.995, "As challengers took more of the leader's export markets, the leader added limits on whole sectors\n"
         "to duties on single products, and tariffs on all goods only once much of its economy was overtaken",
         fontsize=8.6, fontweight="semibold", color=INK, va="top")
fig.text(pa.x0, pa.y1 + 0.04, "Share of the leader's manufactured exports in product groups where the challenger now exports more",
         fontsize=7.2, color=MUTED, va="bottom")
fig.text(pb.x0, pb.y1 + 0.012, "What the leader did, from mild (bottom) to severe (top); each dot is one measure", fontsize=7.2,
         color=MUTED, va="bottom")
save(fig, "fig_ladder")

# ============================================================ 2. rank of the start year
src = (D / "pooled_tests.py").read_text().split("lab = {")[0]
ns = {"__file__": str(D / "pooled_tests.py")}
sys.path.insert(0, str(D))
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "pooled_tests_data", "exec"), ns)
U, E, ureg, ereg, UG = ns["U"], ns["E"], ns["ureg"], ns["ereg"], ns["UG"]
us_cov, eu_cov = (lambda r, t, c: t in r.target.split(";") and ns["us_covers"](r, "s1", c)), ns["eu_covers"]
CH = {"JP": "Japan", "KR": "Korea", "CN": "China"}
LAB = {"B-03": "steel", "B-05": "specialty steel", "B-06": "footwear", "B-07": "colour TVs", "B-08": "colour TVs",
       "B-09": "steel trigger prices", "B-10": "cars", "B-12": "specialty steel", "B-13": "steel", "B-14": "semiconductors",
       "B-15": "machine tools", "E-01": "motorcycles (Italy)", "E-03": "video recorders", "E-04": "cars",
       "E-09": "footwear (Italy)", "E-10": "footwear (France)", "E-12": "six consumer goods"}


def ranks(P, reg_, idcol, cov, skip, inc):
    Z = P.set_index(["challenger", "code", "year"]).lr
    out = []
    for _, r in reg_.iterrows():
        if r[idcol] in skip:
            continue
        for t in str(r.target).split(";"):
            if t not in CH:
                continue
            grp = [c for c in P[P.challenger == t].code.unique() if cov(r, t, c)]
            if not grp:
                continue
            y0 = int(float(r.year))
            v = np.array([np.nanmean([Z.get((t, c, y0 + k), np.nan) for c in grp]) for k in range(-10, 11)])
            if np.isnan(v[10]):
                continue
            ok = v[~np.isnan(v)]
            rank = int((ok > v[10]).sum()) + 1
            out.append(dict(inc=inc, label=f"{LAB.get(r[idcol], r[idcol])}, {CH[t]} {y0}", rank=rank, n=len(ok)))
    return out


R = pd.DataFrame(ranks(U, ureg, "instrument_id", us_cov, UG, "US") + ranks(E, ereg, "eu_id", eu_cov, set(), "EC"))
R = R.sort_values(["inc", "rank"], ascending=[False, True]).reset_index(drop=True)
top5 = int((R["rank"] <= 5).sum())
print(f"rank of start year: {top5} of {len(R)} in the top five of their window; median rank {R['rank'].median()}; "
      f"years per window {R.n.min()}-{R.n.max()}")
R.to_csv(OUT / "fig_rank_data.csv", index=False)
fig, ax = plt.subplots(figsize=(6.4, 4.6))
ax.axvspan(0.5, 5.5, color="#eef3fa", zorder=0)
ax.text(3, -1.0, "top five years", ha="center", fontsize=6.8, color=MID, va="center")
ax.text(22.5, -1.0, f"if limits came in random years: about {len(R) * 5 / 21:.0f} of {len(R)} in the top five",
        fontsize=6.6, color=MUTED, va="center")
for i, r in R.iterrows():
    y = len(R) - i + (0.6 if r.inc == "US" else 0)
    ax.plot([1, r.n], [y, y], color=GRID, lw=0.8, zorder=1)
    ax.plot(r["rank"], y, "o", ms=6, color=BLUE if r.inc == "US" else ORANGE, mec="white", mew=0.8, zorder=3)
    ax.text(r.n + 0.6, y, r.label, fontsize=6.6, color=INK, va="center")
nus = int((R.inc == "US").sum())
ax.text(0.3, len(R) + 1.6, "United States, against Japan and Korea", fontsize=7.4, color=BLUE, fontweight="semibold", ha="left")
ax.text(0.3, len(R) - nus + 0.6 + 0.0, "European Community", fontsize=7.4, color=ORANGE, fontweight="semibold", ha="left",
        va="bottom")
ax.set_xlim(0.3, 31)
ax.set_ylim(-1.6, len(R) + 2.4)
ax.set_yticks([])
ax.set_xticks([1, 5, 10, 15, 21])
ax.set_xticklabels(["1\nstrongest", "5", "10", "15", "21\nweakest"])
ax.set_xlabel("Rank of the start year among the 21 years from ten years before to ten years after,\n"
              "by the challenger's exports relative to the leader's in the products concerned", fontsize=7.4)
tidy(ax, grid=None)
ax.spines["bottom"].set_bounds(1, 21)
ax.set_title(f"In {top5} of {len(R)} cases, the leader limited a sector in one of the challenger's five strongest years",
             loc="left", fontsize=8.6, fontweight="semibold", color=INK, pad=8)
save(fig, "fig_rank")

# ============================================================ 3. voice before displacement
V = pd.read_csv(D / "ds1_share_test.csv")
NM = {"textiles": "textiles", "steel": "steel", "televisions": "TVs", "cars": "cars", "semiconductors": "chips",
      "machine_tools": "machine tools", "ships": "ships", "footwear": "footwear", "cameras": "cameras", "toys": "toys",
      "glass_ceramics": "glass", "bearings": "bearings", "tires": "tyres", "plywood": "plywood", "washers": "washers",
      "telecom": "telecom", "leather": "leather", "travel_goods": "luggage", "metals": "metals", "optics": "optics"}
fig, axs = plt.subplots(2, 1, figsize=(6.4, 3.8), sharex=True)
for ax, (c, nm) in zip(axs, (("JP", "Japan"), ("KR", "Korea"))):
    s = V[V.challenger == c]
    for meas, y, col in ((True, 1, BLUE), (False, 0, GRAY)):
        t = s[s.measure == meas].sort_values("volume_pre")
        ax.plot(t.volume_pre.clip(lower=0.8), [y] * len(t), "o", ms=6.5, color=col, mec="white", mew=0.8, zorder=3)
        last = {}
        for j, r in enumerate(t.itertuples()):
            x = max(r.volume_pre, 0.8)
            side = 1 if meas else -1
            tier = 0
            while (side, tier) in last and x / last[(side, tier)] < 1.6:
                tier += 1
            last[(side, tier)] = x
            ax.text(x, y + side * (0.26 + 0.2 * tier), NM.get(r.sector, r.sector), ha="center",
                    va="bottom" if side > 0 else "top", fontsize=6.0, color=INK)
        m = t.volume_pre.mean()
        ax.plot([m, m], [y - 0.18, y + 0.18], color=col, lw=2, zorder=2)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["no broad\nmeasure", "broad\nmeasure"], fontsize=7, color=INK)
    ax.set_ylim(-1.2, 2.1)
    ax.set_xscale("log")
    tidy(ax, grid="x")
    ax.text(0.85, 1.95, nm, fontsize=8, fontweight="semibold", color=INK, va="center")
axs[1].set_xlim(0.8, 500)
axs[1].set_xticks([1, 3, 10, 30, 100, 300])
axs[1].xaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:g}"))
axs[1].xaxis.set_minor_locator(mt.NullLocator())
axs[1].set_xlabel("Mentions of the sector in Congress per million words, five years before the challenger's exports\n"
                  "overtook American exports (log scale; short bar: mean)", fontsize=7.4)
axs[0].set_title("Congress had debated the sectors that later got broad protection far more, before they lost",
                 loc="left", fontsize=8.6, fontweight="semibold", color=INK, pad=8)
fig.subplots_adjust(hspace=0.25)
save(fig, "fig_voice")
print("done")
