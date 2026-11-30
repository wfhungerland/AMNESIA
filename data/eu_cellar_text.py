"""EU register: download the English PDF of an act from Cellar by CELEX number and return its text.

Usage: python3 data/eu_cellar_text.py CELEX [CELEX ...]   (texts cached in data/raw/eu_cellar/text/)
"""
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

D = Path(__file__).resolve().parent
T = D / "raw" / "eu_cellar" / "text"
T.mkdir(parents=True, exist_ok=True)
SP = "https://publications.europa.eu/webapi/rdf/sparql?"
Q = """PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
SELECT ?item ?type WHERE {{
  ?w cdm:resource_legal_id_celex "{c}"^^xsd:string .
  ?e cdm:expression_belongs_to_work ?w ; cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> .
  ?m cdm:manifestation_manifests_expression ?e ; cdm:manifestation_type ?type .
  ?item cdm:item_belongs_to_manifestation ?m . }}"""


def text(celex):
    f = T / f"{celex}.txt"
    if f.exists():
        return f.read_text()
    url = SP + urllib.parse.urlencode({"query": Q.format(c=celex), "format": "text/csv"})
    rows = urllib.request.urlopen(url, timeout=120).read().decode().splitlines()[1:]
    items = [r.split(",")[0].strip('"') for r in rows]
    pdf = next((i for i, r in zip(items, rows) if "pdf" in r), items[0] if items else None)
    if not pdf:
        return ""
    p = T / f"{celex}.pdf"
    p.write_bytes(urllib.request.urlopen(pdf.replace("http://", "https://"), timeout=120).read())
    t = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
    f.write_text(t)
    return t


if __name__ == "__main__":
    for c in sys.argv[1:]:
        print("=" * 20, c)
        print(" ".join(text(c).split())[:2500])
