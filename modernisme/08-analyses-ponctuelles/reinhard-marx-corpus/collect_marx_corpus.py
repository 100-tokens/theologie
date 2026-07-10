#!/usr/bin/env python3
import csv
import hashlib
import html
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://www.erzbistum-muenchen.de"
ROOT = Path(__file__).resolve().parent
RAW = ROOT / "sources-pdf"
TXT = ROOT / "textes-sources"
IDX = ROOT / "index-pages"
MANIFEST = ROOT / "manifest.csv"

SECTIONS = {
    "predigten": "/ueber-das-erzbistum/erzbischof/im-wortlaut/predigten-und-verkuendigungen/archiv-predigten",
    "hirtenworte": "/ueber-das-erzbistum/erzbischof/im-wortlaut/hirtenworte-und-pastoralschreiben/archiv-hirtenworte",
    "veroeffentlichungen": "/ueber-das-erzbistum/erzbischof/im-wortlaut/veroeffentlichungen/archiv-veroeffentlichungen",
}

DBK_URLS = [
    "https://www.dbk.de/presse/aktuelles/meldung/predigt-von-kardinal-reinhard-marx-bei-der-eucharistiefeier-zur-herbst-vollversammlung-der-deutschen-bischofskonferenz-am-24-september-2025-in-fulda",
    "https://www.dbk.de/presse/aktuelles/meldung/predigt-von-kardinal-marx-bei-der-herbst-vollversammlung-in-wiesbaden-naurod",
    "https://www.dbk.de/presse/aktuelles/meldung/predigt-von-kardinal-marx-bei-der-fruehjahrs-vollversammlung-in-augsburg",
    "https://www.dbk.de/presse/aktuelles/meldung/kardinal-marx-predigt-im-gottesdienst-der-herbst-vollversammlung-2022-in-fulda",
    "https://www.dbk.de/presse/aktuelles/meldung/kardinal-marx-predigt-anlaesslich-der-fruehjahrs-vollversammlung-in-dresden",
    "https://www.dbk.de/presse/aktuelles/meldung/kardinal-marx-predigt-anlaesslich-der-fruehjahrs-vollversammlung-in-vierzehnheiligen",
    "https://www.dbk.de/presse/aktuelles/meldung/predigt-von-kardinal-reinhard-marx-zum-gottesdienst-am-ostersonntag-im-liebfrauendom-in-muenchen",
]

UA = "Mozilla/5.0 corpus-research"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()


def clean_text(s: str) -> str:
    s = re.sub(r"<script[\s\S]*?</script>", " ", s, flags=re.I)
    s = re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def slug(s: str) -> str:
    s = html.unescape(s)
    s = s.lower()
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:90] or "document"


def abs_url(href: str) -> str:
    href = html.unescape(href)
    return urllib.parse.urljoin(BASE, href)


def title_near(html_text: str, pos: int) -> str:
    window = html_text[max(0, pos - 1200):pos]
    heads = re.findall(r"<h[234][^>]*>([\s\S]*?)</h[234]>", window, flags=re.I)
    if heads:
        return clean_text(heads[-1])
    text = clean_text(window)
    return text[-140:]


def extract_pdf_links(page_html: str):
    seen = set()
    for m in re.finditer(r'href="([^"]*(?:content/download|cms-media|\.pdf)[^"]*)"', page_html, flags=re.I):
        url = abs_url(m.group(1))
        if url in seen:
            continue
        seen.add(url)
        yield url, title_near(page_html, m.start())


def extract_main_html_text(page_html: str) -> str:
    m = re.search(r"<main[\s\S]*?</main>", page_html, flags=re.I)
    if m:
        return clean_text(m.group(0))
    return clean_text(page_html)


def save_pdf_text(pdf_path: Path, txt_path: Path):
    try:
        subprocess.run(["pdftotext", "-layout", str(pdf_path), str(txt_path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        txt_path.write_text("", encoding="utf-8")


def main():
    for d in (RAW, TXT, IDX):
        d.mkdir(parents=True, exist_ok=True)

    rows = []
    doc_id = 0

    for section, path in SECTIONS.items():
        years = range(2008, 2027)
        for year in years:
            url = f"{BASE}{path}/{year}"
            try:
                data = fetch(url)
            except Exception as e:
                continue
            page_html = data.decode("utf-8", "ignore")
            (IDX / f"{section}-{year}.html").write_text(page_html, encoding="utf-8")
            pdf_links = list(extract_pdf_links(page_html))
            for pdf_url, title in pdf_links:
                doc_id += 1
                name = f"{doc_id:04d}-{year}-{section}-{slug(title)}"
                pdf_path = RAW / f"{name}.pdf"
                txt_path = TXT / f"{name}.txt"
                try:
                    pdf = fetch(pdf_url)
                    pdf_path.write_bytes(pdf)
                    sha = hashlib.sha256(pdf).hexdigest()
                    save_pdf_text(pdf_path, txt_path)
                    chars = len(txt_path.read_text(encoding="utf-8", errors="ignore"))
                    status = "ok"
                except Exception as e:
                    sha = ""
                    chars = 0
                    status = f"error: {e}"
                rows.append({
                    "id": name,
                    "section": section,
                    "year": year,
                    "title": title,
                    "url": pdf_url,
                    "source_page": url,
                    "format": "pdf",
                    "text_file": str(txt_path.relative_to(ROOT)),
                    "chars": chars,
                    "sha256": sha,
                    "status": status,
                })
                time.sleep(0.15)

    for url in DBK_URLS:
        try:
            data = fetch(url)
            page_html = data.decode("utf-8", "ignore")
        except Exception as e:
            continue
        doc_id += 1
        title_match = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", page_html, flags=re.I)
        title = clean_text(title_match.group(1)) if title_match else url.rsplit("/", 1)[-1]
        name = f"{doc_id:04d}-dbk-{slug(title)}"
        txt_path = TXT / f"{name}.txt"
        txt_path.write_text(extract_main_html_text(page_html), encoding="utf-8")
        rows.append({
            "id": name,
            "section": "dbk",
            "year": "",
            "title": title,
            "url": url,
            "source_page": url,
            "format": "html",
            "text_file": str(txt_path.relative_to(ROOT)),
            "chars": len(txt_path.read_text(encoding="utf-8", errors="ignore")),
            "sha256": hashlib.sha256(page_html.encode("utf-8")).hexdigest(),
            "status": "ok",
        })

    with MANIFEST.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "section", "year", "title", "url", "source_page", "format", "text_file", "chars", "sha256", "status"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"rows={len(rows)} manifest={MANIFEST}")


if __name__ == "__main__":
    main()
