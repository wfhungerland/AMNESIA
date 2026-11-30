"""Panel review (Pfister): breadth of displacement in the years where two classifications overlap.

Fig. 3 splices SITC Rev. 1 (to 1991), SITC Rev. 3 (1992-2007) and HS four-digit headings (from 2008). This script
reports the share of US manufactured exports in overtaken groups under both classifications in the overlap years
(SITC Rev. 1 and Rev. 3: 1992-1999; SITC Rev. 3 and HS: 2008-2009). Input: data/cases_breadth.csv.
Output: data/cases_breadth_overlap.txt
"""
from pathlib import Path
import pandas as pd

D = Path(__file__).resolve().parent
b = pd.read_csv(D / "cases_breadth.csv")
w = b.pivot_table(index=["challenger", "year"], columns="data", values="us_exports_share_overtaken") * 100
w = w[w.notna().sum(axis=1) >= 2].round(1)
(D / "cases_breadth_overlap.txt").write_text("Share of US manufactured exports in overtaken groups, per cent, overlap years\n"
                                             + w.to_string() + "\n")
print(w.to_string())
