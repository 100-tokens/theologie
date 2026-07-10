#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen


BASE = "https://www.vatican.va"
INDEX = f"{BASE}/content/leo-xiv/fr/audiences/2026.index.html"
OUT = Path("modernisme/08-analyses-ponctuelles/leon-xiv-catecheses-vatican2")


def fetch(url: str) -> str:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def clean_text(s: str) -> str:
    s = re.sub(r"<script\b.*?</script>", " ", s, flags=re.I | re.S)
    s = re.sub(r"<style\b.*?</style>", " ", s, flags=re.I | re.S)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</p\s*>", "\n\n", s, flags=re.I)
    s = re.sub(r"</h[1-6]\s*>", "\n\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"\r", "\n", s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n[ \t]+", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")[:90]


def extract_title_links(index_html: str) -> list[dict]:
    docs = []
    for href, title_html in re.findall(r'<h2><a href="([^"]+)">(.*?)</a></h2>', index_html, flags=re.S):
        title = clean_text(title_html)
        needle = title.lower()
        if "concile vatican ii" not in needle and "concile vatican" not in needle:
            continue
        if "catéchèse" not in needle and "catechese" not in needle:
            continue
        url = urljoin(BASE, href)
        m = re.search(r"/documents/(\d{8})-", url)
        date = m.group(1) if m else ""
        docs.append({"date": date, "title": title, "url": url, "slug": slugify(title)})
    return sorted(docs, key=lambda d: d["date"])


def extract_main_text(page_html: str) -> str:
    m = re.search(r'<div class="text parbase">(.*?)<div class="clearfix"></div>', page_html, flags=re.S)
    if not m:
        m = re.search(r'<main.*?</main>', page_html, flags=re.S)
    body = m.group(1) if (m and m.lastindex) else (m.group(0) if m else page_html)
    text = clean_text(body)
    start = text.find("LÉON XIV")
    if start == -1:
        start = text.find("LEON XIV")
    if start > 0:
        text = text[start:]
    return text


def score_doc(text: str, title: str) -> tuple[int, int, list[str]]:
    t = (title + "\n" + text).lower()
    floor = 0
    severe = 0
    flags = []

    if any(x in t for x in ["tradition", "écriture", "ecriture", "révélation", "revelation", "dépôt", "depot"]):
        if any(x in t for x in ["progresse", "croît", "croit", "se développe", "developpe"]):
            floor += 3
            severe += 3
            flags.append("C3=1")
    if "nostrae salutis causa" in t or "salutis causa" in t or "vérité que dieu a voulu voir consignée" in t:
        floor += 2
        severe += 2
        flags.append("C5=1")
    if any(x in t for x in ["peuple de dieu", "subsistit", "hiérarch", "hierarch", "collégial", "collegial"]):
        severe += 2
        flags.append("C10 borne 1")
    if any(x in t for x in ["signes des temps", "dialogue", "monde contemporain", "renouveau", "réforme", "reforme", "adapt"]):
        floor += 1
        severe += 1
        flags.append("C14=1")
    if any(x in t for x in ["sciences humaines", "méthode historico", "critique historique"]):
        severe += 2
        flags.append("C7 borne 1")

    # Verrous forts courants dans les catéchèses : limiter les scores individuels.
    floor = min(floor, 4)
    severe = max(severe, floor)
    severe = min(severe, 8)
    return floor, severe, flags


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for sub in ["sources-html", "textes-sources", "extraits"]:
        (OUT / sub).mkdir(exist_ok=True)

    index_html = fetch(INDEX)
    (OUT / "sources-html" / "index-2026.html").write_text(index_html, encoding="utf-8")
    docs = extract_title_links(index_html)

    manifest = []
    for i, d in enumerate(docs, 1):
        page = fetch(d["url"])
        text = extract_main_text(page)
        slug = f"{i:02d}-{d['date']}-{d['slug']}"
        html_path = OUT / "sources-html" / f"{slug}.html"
        text_path = OUT / "textes-sources" / f"texte-integral-{slug}.md"
        html_path.write_text(page, encoding="utf-8")
        text_path.write_text(f"# {d['title']}\n\nSource: {d['url']}\n\n{text}\n", encoding="utf-8")
        floor, severe, flags = score_doc(text, d["title"])
        manifest.append({**d, "n": i, "html": str(html_path), "text": str(text_path), "plancher": floor, "borne": severe, "flags": flags})

    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = ["# Synthese - Catecheses de Leon XIV sur Vatican II", "", f"- Corpus chiffre : **{len(manifest)} audiences/catecheses**.", f"- Score plancher cumule : **{sum(d['plancher'] for d in manifest)}/{len(manifest)*90}**.", f"- Borne severe cumulee : **{sum(d['borne'] for d in manifest)}/{len(manifest)*90}**.", "", "| N | Date | Titre | Plancher | Borne |", "|---:|---|---|---:|---:|"]
    for d in manifest:
        lines.append(f"| {d['n']:02d} | {d['date']} | [{d['title']}]({d['url']}) | {d['plancher']}/90 | {d['borne']}/90 |")
    (OUT / "99-SYNTHESE-LEON-XIV-CATECHESES-VATICAN-II.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(manifest)} docs to {OUT}")


if __name__ == "__main__":
    main()
