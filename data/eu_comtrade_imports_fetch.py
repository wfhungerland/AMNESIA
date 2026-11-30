"""EU register: exports of Japan, Korea and China to the twelve EC members, SITC Rev. 1 three-digit groups, 1962-1999
(UN Comtrade, reporter = challenger, partners = EC-12 member codes). Measures import pressure in the EC market.
Output: data/raw/comtrade_ch_to_ec12_s1_ag3.csv (reporter, partner, year, sitc3, value)
Call from the repository root: python3 data/eu_comtrade_imports_fetch.py
"""
import json
import os
import time
import urllib.request
from pathlib import Path

import pandas as pd

D = Path(__file__).resolve().parent
OUT = D / "raw" / "comtrade_ch_to_ec12_s1_ag3.csv"
EC = [280, 276, 250, 251, 380, 381, 528, 58, 56, 442, 826, 208, 372, 300, 724, 620]
API = ("https://comtradeapi.un.org/data/v1/get/C/A/S1?reporterCode={rep}&period={per}&partnerCode={par}&flowCode=X"
       "&cmdCode=AG3&motCode=0&partner2Code=0&customsCode=C00")
rows = []
for rep in (392, 410, 156):
    for y0 in range(1962, 2000, 4):
        years = list(range(y0, min(y0 + 4, 2000)))
        url = API.format(rep=rep, per=",".join(map(str, years)), par=",".join(map(str, EC)))
        for t in range(5):
            try:
                req = urllib.request.Request(url, headers={"Ocp-Apim-Subscription-Key": os.environ.get("COMTRADE_KEY", "dummy")})
                with urllib.request.urlopen(req, timeout=240) as r:
                    data = json.load(r).get("data", [])
                rows += [{"reporter": v["reporterCode"], "partner": v["partnerCode"], "year": int(v["period"]),
                          "sitc3": v["cmdCode"], "value": v["primaryValue"]} for v in data]
                print(rep, y0, len(data), flush=True)
                break
            except Exception as e:
                print(rep, y0, "retry", t, type(e).__name__, flush=True)
                time.sleep(5 * (t + 1))
        time.sleep(1.2)
pd.DataFrame(rows).drop_duplicates().to_csv(OUT, index=False)
print("done")
