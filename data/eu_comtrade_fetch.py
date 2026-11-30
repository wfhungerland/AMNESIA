"""EU register sweep: exports of the twelve EC members (EC-12) to the world and to each other, SITC Rev. 1, three-digit
groups (AG3), 1962-1999, from UN Comtrade. Extra-EC exports = exports to the world minus exports to the other members.
The EC-12 is held fixed over the period (one incumbent market). Reporter codes follow Comtrade: Germany 280 to 1990 and
276 from 1991, Belgium-Luxembourg 58 to 1998 and Belgium 56 and Luxembourg 442 from 1999, Italy 380/381, France 250/251.
Output: data/raw/comtrade_ec12_s1_ag3.csv (reporter, partner, year, sitc3, value)
Call from the repository root: python3 data/eu_comtrade_fetch.py
"""
import json
import os
import time
import urllib.request
from pathlib import Path

import pandas as pd

D = Path(__file__).resolve().parent
OUT = D / "raw" / "comtrade_ec12_s1_ag3.csv"
EC = [280, 276, 250, 251, 380, 381, 528, 58, 56, 442, 826, 208, 372, 300, 724, 620]
API = ("https://comtradeapi.un.org/data/v1/get/C/A/S1?reporterCode={rep}&period={per}&partnerCode={par}&flowCode=X"
       "&cmdCode=AG3&motCode=0&partner2Code=0&customsCode=C00")
done = pd.read_csv(OUT) if OUT.exists() else pd.DataFrame(columns=["reporter", "partner", "year", "sitc3", "value"])
have = set(zip(done.reporter, done.year))
rows = []
par = ",".join(["0"] + [str(c) for c in EC])
for rep in EC:
    for y0 in range(1962, 2000, 4):
        years = [y for y in range(y0, min(y0 + 4, 2000)) if (rep, y) not in have]
        if not years:
            continue
        url = API.format(rep=rep, per=",".join(map(str, years)), par=par)
        for t in range(5):
            try:
                req = urllib.request.Request(url, headers={"Ocp-Apim-Subscription-Key": os.environ.get("COMTRADE_KEY", "dummy")})
                with urllib.request.urlopen(req, timeout=240) as r:
                    data = json.load(r).get("data", [])
                rows += [{"reporter": v["reporterCode"], "partner": v["partnerCode"], "year": int(v["period"]),
                          "sitc3": v["cmdCode"], "value": v["primaryValue"]} for v in data]
                print(rep, years[0], len(data), flush=True)
                break
            except Exception as e:
                print(rep, years[0], "retry", t, type(e).__name__, flush=True)
                time.sleep(5 * (t + 1))
        time.sleep(1.2)
        if len(rows) > 50000:
            done = pd.concat([done, pd.DataFrame(rows)]); done.to_csv(OUT, index=False); rows = []
pd.concat([done, pd.DataFrame(rows)]).drop_duplicates().to_csv(OUT, index=False)
print("done")
