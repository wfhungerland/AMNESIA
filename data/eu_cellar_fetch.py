"""EU register sweep: legal acts on surveillance, quotas, restraints and safeguards for imports from Japan, Korea and China.

Source: Publications Office of the EU, Cellar SPARQL endpoint (publications.europa.eu/webapi/rdf/sparql), English
titles of all acts with a CELEX number, one query per year 1960-2022. Selection by title: the act names imports
originating in Japan, (South) Korea or (the People's Republic of) China, and contains a word for surveillance,
quantitative limits, quotas, restraint, safeguard or protective measures. Anti-dumping and countervailing acts
are left out (they are product duties, the first rung). Cached per year in data/raw/eu_cellar/.
Output: data/eu_cellar_acts.csv
Call from the repository root: python3 data/eu_cellar_fetch.py
"""
import io
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

D = Path(__file__).resolve().parent
C = D / "raw" / "eu_cellar"
C.mkdir(parents=True, exist_ok=True)
Q = """PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
SELECT DISTINCT ?celex ?date ?title WHERE {
  ?w cdm:resource_legal_id_celex ?celex .
  ?w cdm:work_date_document ?date .
  ?e cdm:expression_belongs_to_work ?w ; cdm:expression_title ?title ;
     cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> .
  FILTER(?date >= "Y-01-01"^^xsd:date && ?date <= "Y-12-31"^^xsd:date)
  FILTER(CONTAINS(LCASE(STR(?title)), "japan") || CONTAINS(LCASE(STR(?title)), "korea") || CONTAINS(LCASE(STR(?title)), "china"))
  FILTER(CONTAINS(LCASE(STR(?title)), "surveillance") || CONTAINS(LCASE(STR(?title)), "quantitative") || CONTAINS(LCASE(STR(?title)), "quota") || CONTAINS(LCASE(STR(?title)), "restraint") || CONTAINS(LCASE(STR(?title)), "safeguard") || CONTAINS(LCASE(STR(?title)), "protective") || CONTAINS(LCASE(STR(?title)), "arrangement") || CONTAINS(LCASE(STR(?title)), "moderation") || CONTAINS(LCASE(STR(?title)), "limit"))
}"""


def year(y):
    f = C / f"{y}.csv"
    if f.exists() and f.stat().st_size > 0:
        return pd.read_csv(f)
    url = "https://publications.europa.eu/webapi/rdf/sparql?" + urllib.parse.urlencode(
        {"query": Q.replace("Y-", f"{y}-"), "format": "text/csv"})
    for i in range(4):
        try:
            with urllib.request.urlopen(url, timeout=280) as r:
                t = r.read().decode("utf-8")
            f.write_text(t, encoding="utf-8")
            return pd.read_csv(io.StringIO(t))
        except Exception as e:
            print(y, "retry", i, type(e).__name__, flush=True)
            time.sleep(10 * (i + 1))
    return pd.DataFrame(columns=["celex", "date", "title"])


A = pd.concat([year(y) for y in range(1960, 2023)], ignore_index=True)
A = A[~A.celex.astype(str).str.contains(r"R\(\d+\)$")]  # corrigenda
A = A[~A.title.str.contains("dumping|countervailing|subsid", case=False)]
A.drop_duplicates("celex").sort_values("date").to_csv(D / "eu_cellar_acts.csv", index=False)
print(len(A), "acts")
