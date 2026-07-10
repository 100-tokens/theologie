#!/usr/bin/env python3
import json
import re
import subprocess
import time
import urllib.request
from html import unescape
from pathlib import Path

# NOTE MIGRATION 2026-07-10 : le corpus source Vatican II vit desormais sous
# sources/magistere/vatican2/ (ADR-0003). Les fichiers francais portent le suffixe _fr.
# Ce script de construction (one-shot, deja execute) a ete repointe en consequence.
ROOT = Path("modernisme/04-analyses/vatican2")
SRC = Path("sources/magistere/vatican2")
HTML = SRC / "html-vatican-va-fr"
FULL = SRC / "traduction-travail-fr"

DOCS = [
    ("01", "SC", "Sacrosanctum Concilium", "const", "19631204", "sacrosanctum-concilium", "Constitution sur la liturgie"),
    ("02", "IM", "Inter Mirifica", "decree", "19631204", "inter-mirifica", "Décret sur les moyens de communication sociale"),
    ("03", "LG", "Lumen Gentium", "const", "19641121", "lumen-gentium", "Constitution dogmatique sur l'Église"),
    ("04", "OE", "Orientalium Ecclesiarum", "decree", "19641121", "orientalium-ecclesiarum", "Décret sur les Églises orientales catholiques"),
    ("05", "UR", "Unitatis Redintegratio", "decree", "19641121", "unitatis-redintegratio", "Décret sur l'œcuménisme"),
    ("06", "CD", "Christus Dominus", "decree", "19651028", "christus-dominus", "Décret sur la charge pastorale des évêques"),
    ("07", "PC", "Perfectae Caritatis", "decree", "19651028", "perfectae-caritatis", "Décret sur la rénovation de la vie religieuse"),
    ("08", "OT", "Optatam Totius", "decree", "19651028", "optatam-totius", "Décret sur la formation des prêtres"),
    ("09", "GE", "Gravissimum Educationis", "decl", "19651028", "gravissimum-educationis", "Déclaration sur l'éducation chrétienne"),
    ("10", "NA", "Nostra Aetate", "decl", "19651028", "nostra-aetate", "Déclaration sur les religions non chrétiennes"),
    ("11", "DV", "Dei Verbum", "const", "19651118", "dei-verbum", "Constitution dogmatique sur la Révélation divine"),
    ("12", "AA", "Apostolicam Actuositatem", "decree", "19651118", "apostolicam-actuositatem", "Décret sur l'apostolat des laïcs"),
    ("13", "DH", "Dignitatis Humanae", "decl", "19651207", "dignitatis-humanae", "Déclaration sur la liberté religieuse"),
    ("14", "AG", "Ad Gentes", "decree", "19651207", "ad-gentes", "Décret sur l'activité missionnaire de l'Église"),
    ("15", "PO", "Presbyterorum Ordinis", "decree", "19651207", "presbyterorum-ordinis", "Décret sur le ministère et la vie des prêtres"),
    ("16", "GS", "Gaudium et Spes", "const", "19651207", "gaudium-et-spes", "Constitution pastorale sur l'Église dans le monde de ce temps"),
]


def url(doc_type, date, slug, lang="fr"):
    return f"https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_{doc_type}_{date}_{slug}_{lang}.html"


def fetch(u, dest):
    if dest.exists() and dest.stat().st_size:
        return dest.read_bytes()
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=45).read()
    dest.write_bytes(data)
    time.sleep(0.1)
    return data


def html_to_plain(data):
    proc = subprocess.run(
        ["pandoc", "-f", "html", "-t", "plain"],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    text = proc.stdout.decode("utf-8", "ignore").replace("\xa0", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def body_html(data):
    raw = data.decode("iso-8859-1", "ignore")
    m = re.search(r"<td[^>]*align=[\"']left[\"'][^>]*height=[\"']50[\"'][^>]*.*?</td>\s*</tr>", raw, re.S | re.I)
    if m:
        return m.group(0).encode("iso-8859-1", "ignore")
    m = re.search(r"<div id=[\"']corpo[\"'][^>]*>(.*?)</div>", raw, re.S | re.I)
    if m:
        return m.group(1).encode("iso-8859-1", "ignore")
    return data


def trim_vatican_plain(text):
    # Keep the document body while preserving enough header context to verify origin.
    for marker in ["CONSTITUTION", "DÉCRET", "DECLARATION", "DÉCLARATION"]:
        pos = text.find(marker)
        if pos > 0:
            text = text[pos:]
            break
    for marker in ["© Copyright", "Copyright", "The Holy See", "Retour"]:
        pos = text.find(marker)
        if pos > 2000:
            text = text[:pos]
    return text.strip()


def main():
    HTML.mkdir(parents=True, exist_ok=True)
    FULL.mkdir(parents=True, exist_ok=True)
    manifest = []
    for n, code, title, typ, date, slug, desc in DOCS:
        u = url(typ, date, slug, "fr")
        h = HTML / f"{n}-{slug}.html"
        data = fetch(u, h)
        text = trim_vatican_plain(html_to_plain(body_html(data)))
        out = FULL / f"{n}-{slug}.md"
        out.write_text(f"# {title}\n\nSource officielle : {u}\n\nDescription : {desc}\n\n{text}\n", encoding="utf-8")
        manifest.append({"n": n, "code": code, "title": title, "type": typ, "date": date, "slug": slug, "url": u, "source": str(out)})
        print(f"{n} {code} {len(text)} {u}")
    (ROOT / "manifest-vatican2-16.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
