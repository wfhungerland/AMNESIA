"""Committee point: the rule test of 1993. Do national quotas disappear with the internal market?

Until 1992 member states could keep national quantitative restrictions and, under Article 115 EEC, block indirect
imports through other members. With the internal market (1 January 1993) these national measures had to go; Council
Regulation (EC) No 519/94 replaced the remaining national quotas on imports from state-trading countries by Community
quotas (recitals; OJ L 67, 10.3.1994, p. 89). If the European response to import surges in national markets was a
product of the old rules, national measures should vanish after 1992, and later measures should be Community measures.
Data: data/eu_cellar_acts.csv (974 acts and questions from Cellar that name Japan, Korea or China; English titles).
National-market act: a legal act (CELEX sector 3) whose title names a member-state market (imports into a member state,
an authorisation of a member state, a national or regional quota, or Article 115).
Community quota act: a legal act whose title sets or administers quantitative limits and names no member-state market.
Output: data/eu_rule1993.txt
"""
from pathlib import Path
import re
import warnings

import pandas as pd

warnings.filterwarnings("ignore")
D = Path(__file__).resolve().parent
a = pd.read_csv(D / "eu_cellar_acts.csv")
a["y"] = pd.to_datetime(a.date, errors="coerce").dt.year
MS = r"(Italy|France|Spain|Portugal|Greece|Ireland|the United Kingdom|Benelux|Germany|Denmark|Belgium|the Netherlands|Luxembourg)"
ADJ = (r"(Italian|French|Hellenic|Portuguese|Irish) Republic|Kingdom of (Spain|Denmark|Belgium|the Netherlands)|United Kingdom|"
       r"Federal Republic of Germany|Grand Duchy")
NAT = re.compile(rf"(imported into|import(s|ed)? in|into) {MS}|authori[sz]ing (the )?({ADJ})|"
                 r"(French|Italian|Spanish|Portuguese|Greek|Irish|British|German|Danish|Benelux) (import )?quota|regional quota|Article 115", re.I)
QUOTA = re.compile(r"quantitative (limit|quota|restriction)|quotas? (for|on)|import quota|Community quota", re.I)
a["act"] = a.celex.astype(str).str[0].eq("3")
a["national"] = a.title.str.contains(NAT)
a["community_quota"] = ~a.national & a.title.str.contains(QUOTA)
a["textile"] = a.title.str.contains(r"textile|clothing", case=False)
per = pd.cut(a.y, [1957, 1972, 1980, 1986, 1992, 1999, 2010],
             labels=["1958-1972", "1973-1980", "1981-1986", "1987-1992", "1993-1999", "2000-2010"])
A = a[a.act]
t = A.groupby(per[a.act]).agg(acts=("title", "size"), national=("national", "sum"),
                              national_outside_textiles=("national", lambda s: int((s & ~A.loc[s.index, "textile"]).sum())),
                              community_quota=("community_quota", "sum"))
out = ["Legal acts naming Japan, Korea or China, by period (Cellar, English titles)", t.to_string(), "",
       f"National-market acts 1958-1992: {int(A[A.y <= 1992].national.sum())}; 1993-2010: {int(A[A.y >= 1993].national.sum())}",
       f"Last national-market act: {A[A.national].sort_values('date').iloc[-1].date} "
       f"({A[A.national].sort_values('date').iloc[-1].celex})", "",
       "After 1992 the only dated broad Community measure outside textiles is E-12 (Regulation 519/94, quotas on Chinese "
       "gloves, footwear, tableware, glassware, radios and toys). Its covered groups, from data/pooled_tests.txt: log export "
       "ratio at the start minus the mean over shifted years +0.81; four-year import change minus the shifted mean -0.16."]
(D / "eu_rule1993.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
