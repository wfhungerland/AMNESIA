"""Panel review (Buchheim, Lampe): which foreign country did British debates on each measure name?

For each British response to Germany coded in the core dataset, the debates of the Commons and the Lords on that
measure (selected by title and years, see MEASURES) are read in full from Historic Hansard. The script counts mentions
of Germany and of other trading countries, and compares Germany's share of all country mentions with its share in
all economic debates of the same years (baseline from data/ds1_hansard_sections.csv and the cached texts).
The Import Duties Bill of 1932 lies outside the 1850-1914 corpus; its debates (February to March 1932) are fetched
from the same source and cached in data/raw/hansard/.
Output: data/hansard_motives.csv, data/hansard_motives.txt (with short passages naming Germany).
"""
import html
import re
from pathlib import Path

import pandas as pd

import hansard_salience as H

D = Path(__file__).resolve().parent
C = {"Germany": r"german|germany|germans|prussia|prussian|zollverein",
     "France": r"france|french",
     "Austria-Hungary": r"austria|austrian|hungary|hungarian",
     "Belgium": r"belgium|belgian",
     "Netherlands": r"holland|dutch|netherlands",
     "United States": r"america|american|americans|united states",
     "Russia": r"russia|russian",
     "Japan": r"japan|japanese"}
RX = {k: re.compile(rf"\b({v})\b", re.I) for k, v in C.items()}
NEAR = re.compile(r"\b(compet\w*|bount\w*|dumping|cheap\w*|imitat\w*|trade.marks?|made in germany|undersell\w*|subsid\w*)\b", re.I)
MEASURES = [  # id, label, title regex, first year, last year
    ("R-DE-01", "Royal Commission on the depression of trade (1885)", r"depression of trade", 1885, 1886),
    ("R-DE-02", "Merchandise Marks Act (1887)", r"merchandise|fraudulent mark", 1886, 1888),
    ("R-DE-07", "London sugar bounties conference (1887-1889)", r"sugar bount|sugar convention|sugar duties", 1887, 1889),
    ("R-DE-08", "Brussels Sugar Convention (1902-1903)", r"sugar bount|sugar convention|brussels", 1901, 1903),
    ("R-DE-05", "Patents and Designs Act (1907)", r"patents and designs|patents bill|patent", 1906, 1907),
    ("R-DE-06", "Import Duties Act (1932)", r"import duties", 1932, 1932)]

S = pd.read_csv(D / "ds1_hansard_sections.csv")


def sections_1932():
    rows = []
    for day in [d for d in H.days(1932) if d.split("/")[0] in ("feb", "mar")]:
        rows += H.sections(1932, day)
    return pd.DataFrame(rows)


def counts(urls):
    tot = {k: 0 for k in C}
    words, quotes = 0, []
    for u in urls:
        t = html.unescape(H.text_of(H.get(u) or ""))
        words += len(t.split())
        for k, rx in RX.items():
            tot[k] += len(rx.findall(t))
        for m in RX["Germany"].finditer(t):
            s = t[max(0, m.start() - 200):m.end() + 200]
            if NEAR.search(s) and len(quotes) < 3:
                quotes.append((u, s.strip()))
    return tot, words, quotes


rows, out = [], []
S32 = None
for mid, lab, rx, y0, y1 in MEASURES:
    if y0 == 1932:
        S32 = sections_1932() if S32 is None else S32
        sub = S32[S32.title.str.contains(rx, case=False, regex=True)]
        base_urls = []
    else:
        sub = S[S.year.between(y0, y1) & S.title.str.contains(rx, case=False, regex=True)]
        base_urls = S[S.year.between(y0, y1) & S.econ & S.fetched].url
    tot, words, quotes = counts(sub.url)
    n = sum(tot.values())
    r = {"response_id": mid, "measure": lab, "debates": len(sub), "words": words, **tot,
         "germany_share": round(tot["Germany"] / n, 3) if n else None}
    if len(base_urls):
        bt, _, _ = counts(base_urls)
        r["germany_share_baseline"] = round(bt["Germany"] / max(sum(bt.values()), 1), 3)
    rows.append(r)
    lead = max(tot, key=tot.get) if n else "none"
    out.append(f"{mid} {lab}: {len(sub)} debates, {words} words; country mentions " +
               ", ".join(f"{k} {v}" for k, v in sorted(tot.items(), key=lambda x: -x[1]) if v) +
               f"; most named: {lead}; Germany share {r['germany_share']}"
               + (f" (all economic debates of the same years: {r['germany_share_baseline']})" if "germany_share_baseline" in r else ""))
    for u, q in quotes:
        out.append(f"    [{u.split('historic-hansard/')[1]}] ... {q} ...")
pd.DataFrame(rows).to_csv(D / "hansard_motives.csv", index=False)
(D / "hansard_motives.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
