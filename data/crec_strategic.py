"""Round 7, point 5: does an ex-ante list of strategic sectors predict the broad measures against China?

Ex-ante list: the ten priority areas of Made in China 2025 (State Council, Guofa [2015] No. 28, 8 May 2015), announced
three years before the measures of 2018. The 17 displaced sectors of the Congressional test (data/ds1_crec_voice_test.csv)
are coded strictly (the sector's core product is named in a priority area) and broadly (also sectors that a priority
area covers in part). Strict: telecom equipment and semiconductors (new-generation information technology), cars
(new-energy vehicles). Broad adds batteries (new-energy vehicles), solar (power equipment), computers (new-generation
information technology) and steel and aluminium (new materials). One-sided Fisher exact test.
Output: data/crec_strategic.txt
"""
from pathlib import Path
import pandas as pd
from scipy.stats import fisher_exact

D = Path(__file__).resolve().parent
T = pd.read_csv(D / "ds1_crec_voice_test.csv")
STRICT = {"telecom", "semiconductors", "cars"}
BROAD = STRICT | {"batteries", "solar", "computers", "steel", "aluminium"}
out = []
for lab, S in (("strict", STRICT), ("broad", BROAD)):
    s = T.sector.isin(S)
    a, b = int((s & T.measure).sum()), int((s & ~T.measure).sum())
    c, d = int((~s & T.measure).sum()), int((~s & ~T.measure).sum())
    _, p = fisher_exact([[a, b], [c, d]], alternative="greater")
    out.append(f"{lab} coding: priority sectors with a broad measure {a} of {a + b} ({', '.join(T[s & T.measure].sector)}); "
               f"other sectors {c} of {c + d} ({', '.join(T[~s & T.measure].sector)}); one-sided Fisher p={p:.3f}")
(D / "crec_strategic.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
