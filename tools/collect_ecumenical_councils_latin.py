#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import subprocess
import time
import urllib.request
from dataclasses import dataclass, asdict
from pathlib import Path
from urllib.parse import urljoin, unquote


BASE = "https://www.documentacatholicaomnia.eu/"
INDEX = urljoin(BASE, "01_10_Concilia_Oecumenica.html")
ROOT = Path("sources/conciles-oecumeniques")
RAW = ROOT / "raw-dco"
TEXT = ROOT / "latin-text"
HTML_INDEXES = ROOT / "indexes-dco"
MANIFEST_JSON = ROOT / "manifest-conciles-latin.json"
MANIFEST_MD = ROOT / "00-MANIFEST-CONCILES-LATIN.md"

VATICAN2_LATIN_DIR = Path("modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin")


@dataclass
class DownloadedDoc:
    council: str
    council_url: str
    title: str
    lang: str
    wrapper_url: str
    file_url: str
    raw_path: str
    text_path: str | None
    sha256: str
    bytes: int
    conversion: str
    status: str


def request(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()


def fetch(url: str, dest: Path) -> bytes:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return dest.read_bytes()
    data = request(url)
    dest.write_bytes(data)
    time.sleep(0.12)
    return data


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clean_label(raw: str) -> str:
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    return re.sub(r"\s+", " ", raw).strip()


def slugify(value: str) -> str:
    value = html.unescape(value)
    value = value.replace("IIII", "IV")
    replacements = {
        "æ": "ae",
        "œ": "oe",
        "é": "e",
        "è": "e",
        "ê": "e",
        "à": "a",
        "ù": "u",
        "ô": "o",
        "î": "i",
        "ï": "i",
    }
    value = value.lower()
    for src, dst in replacements.items():
        value = value.replace(src, dst)
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return re.sub(r"-+", "-", value).strip("-")[:120]


def parse_links(page: bytes, base_url: str) -> list[tuple[str, str]]:
    text = page.decode("latin-1", "replace")
    links = []
    for href, label in re.findall(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', text, flags=re.I | re.S):
        links.append((urljoin(base_url, href), clean_label(label)))
    return links


def parse_council_index(page: bytes, base_url: str) -> list[dict]:
    text = page.decode("latin-1", "replace")
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", text, flags=re.I | re.S):
        link_match = re.search(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', tr, flags=re.I | re.S)
        if not link_match:
            continue
        href, label = link_match.groups()
        label_clean = clean_label(label)
        row_text = clean_label(tr)
        if " LT" not in f" {row_text} " and ", LT" not in row_text and "__LT." not in href:
            continue
        if not re.search(r"\bLT\b", row_text) and "__LT." not in href and "_LT." not in href:
            continue
        rows.append(
            {
                "wrapper_url": urljoin(base_url, href),
                "title": label_clean,
                "row_text": row_text,
            }
        )
    return rows


def actual_file_url(wrapper_data: bytes, wrapper_url: str) -> str | None:
    text = wrapper_data.decode("latin-1", "replace")
    candidates = []
    for href, _label in re.findall(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', text, flags=re.I | re.S):
        if re.search(r"\.(doc|pdf|txt|html)$", href, flags=re.I) and "/04z/" not in href:
            candidates.append(urljoin(wrapper_url, href))
    for candidate in candidates:
        if re.search(r"\.(doc|pdf)$", candidate, flags=re.I):
            return candidate
    return candidates[0] if candidates else None


def filename_from_url(url: str) -> str:
    name = unquote(url.rsplit("/", 1)[-1])
    name = name.replace(",", "").replace(" ", "_")
    name = re.sub(r"[^A-Za-z0-9._\-\[\]\(\)]", "_", name)
    return name[:180]


def convert_to_text(raw_path: Path, text_path: Path) -> tuple[str, str]:
    text_path.parent.mkdir(parents=True, exist_ok=True)
    suffix = raw_path.suffix.lower()
    try:
        if suffix == ".doc":
            subprocess.run(
                ["textutil", "-convert", "txt", "-output", str(text_path), str(raw_path)],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            return "textutil doc->txt", "ok"
        if suffix == ".pdf":
            subprocess.run(
                ["pdftotext", "-layout", str(raw_path), str(text_path)],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            return "pdftotext -layout", "ok"
        if suffix in {".txt", ".html", ".htm"}:
            text_path.write_text(raw_path.read_text(encoding="latin-1", errors="replace"), encoding="utf-8")
            return "plain copy", "ok"
    except subprocess.CalledProcessError as exc:
        return f"conversion failed: {exc}", "conversion_failed"
    return "unsupported", "unsupported"


def write_markdown_manifest(records: list[DownloadedDoc], council_pages: list[dict]) -> None:
    counts_by_council: dict[str, int] = {}
    for record in records:
        counts_by_council[record.council] = counts_by_council.get(record.council, 0) + 1

    lines = [
        "# Manifest - corpus latin des conciles oecumeniques",
        "",
        "Date de collecte : 2026-07-09.",
        "",
        "Source principale : Documenta Catholica Omnia, section `Concilia Oecumenica`.",
        "",
        "Statut : corpus de travail latin. Pour les premiers conciles, le grec demeure souvent la langue de reference historique ; les fichiers latins recuperes ici servent de version latine de controle et de comparaison lexicale. Pour Vatican II, le corpus latin officiel deja recupere depuis `vatican.va` reste prioritaire.",
        "",
        "## Couverture",
        "",
        "| N | Concile | URL index | Documents LT recuperes |",
        "|---:|---|---|---:|",
    ]
    for i, page in enumerate(council_pages, start=1):
        council = page["label"]
        lines.append(f"| {i} | {council} | {page['url']} | {counts_by_council.get(council, 0)} |")

    lines.extend(
        [
            "",
            "## Regles d'usage",
            "",
            "- Ne pas conclure a une nouveaute doctrinale sur simple absence lexicale.",
            "- Distinguer nouveaute lexicale, semantique, doctrinale, pastorale et disciplinaire.",
            "- Citer le fichier local et, si necessaire, revenir au fichier brut DCO.",
            "- Pour les conciles grecs, noter que le latin est une traduction ou tradition latine de controle, non toujours l'original.",
            "- Pour Vatican II, utiliser d'abord `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/`.",
            "",
            "## Documents recuperes",
            "",
            "| Concile | Titre | Langue | Texte local | Brut local | SHA256 | Statut |",
            "|---|---|---|---|---|---|---|",
        ]
    )
    for record in records:
        text_link = record.text_path or ""
        lines.append(
            "| "
            + " | ".join(
                [
                    record.council,
                    record.title.replace("|", "/"),
                    record.lang,
                    text_link,
                    record.raw_path,
                    record.sha256[:16],
                    record.status,
                ]
            )
            + " |"
        )

    lines.extend(
        [
            "",
            "## Vatican II officiel deja local",
            "",
        ]
    )
    if VATICAN2_LATIN_DIR.exists():
        for path in sorted(VATICAN2_LATIN_DIR.glob("*.md")):
            lines.append(f"- `{path}`")
    else:
        lines.append("- Non trouve : `modernisme/06-analyse-vatican2/textes-sources/langue-reference-latin/`")

    MANIFEST_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    index_data = fetch(INDEX, HTML_INDEXES / "01_10_Concilia_Oecumenica.html")
    council_pages = [
        {"url": url, "label": label}
        for url, label in parse_links(index_data, INDEX)
        if "Concilium" in label and "Historia" not in label and "Vaticanum II" not in label
    ]

    records: list[DownloadedDoc] = []
    for page in council_pages:
        council_slug = slugify(page["label"])
        council_index_path = HTML_INDEXES / f"{council_slug}.html"
        council_data = fetch(page["url"], council_index_path)
        latin_rows = parse_council_index(council_data, page["url"])
        if not latin_rows:
            continue
        for idx, row in enumerate(latin_rows, start=1):
            wrapper_data = fetch(row["wrapper_url"], RAW / council_slug / f"wrapper-{idx:02d}.html")
            file_url = actual_file_url(wrapper_data, row["wrapper_url"])
            if not file_url:
                continue
            raw_name = filename_from_url(file_url)
            raw_path = RAW / council_slug / raw_name
            raw_data = fetch(file_url, raw_path)
            text_path = TEXT / council_slug / (raw_path.stem + ".txt")
            conversion, status = convert_to_text(raw_path, text_path)
            if status != "ok":
                text_path_value = None
            else:
                text_path_value = str(text_path)
            records.append(
                DownloadedDoc(
                    council=page["label"],
                    council_url=page["url"],
                    title=row["title"],
                    lang="LT",
                    wrapper_url=row["wrapper_url"],
                    file_url=file_url,
                    raw_path=str(raw_path),
                    text_path=text_path_value,
                    sha256=sha256(raw_data),
                    bytes=len(raw_data),
                    conversion=conversion,
                    status=status,
                )
            )

    # Add official Vatican II local Latin corpus to the machine manifest without duplicating files.
    if VATICAN2_LATIN_DIR.exists():
        for path in sorted(VATICAN2_LATIN_DIR.glob("*.md")):
            data = path.read_bytes()
            records.append(
                DownloadedDoc(
                    council="1962-1965- Concilium Vaticanum II",
                    council_url="https://www.vatican.va/archive/hist_councils/ii_vatican_council/index.htm",
                    title=path.stem,
                    lang="LA",
                    wrapper_url="",
                    file_url="vatican.va official local corpus",
                    raw_path="",
                    text_path=str(path),
                    sha256=sha256(data),
                    bytes=len(data),
                    conversion="existing vatican.va markdown",
                    status="ok",
                )
            )

    MANIFEST_JSON.write_text(
        json.dumps([asdict(record) for record in records], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    write_markdown_manifest(records, council_pages + [{"url": "https://www.vatican.va/archive/hist_councils/ii_vatican_council/index.htm", "label": "1962-1965- Concilium Vaticanum II"}])

    print(f"Councils indexed: {len(council_pages) + 1}")
    print(f"Documents recorded: {len(records)}")
    print(f"Manifest: {MANIFEST_MD}")


if __name__ == "__main__":
    main()
