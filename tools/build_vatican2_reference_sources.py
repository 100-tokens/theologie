#!/usr/bin/env python3
"""Build local Vatican II reference sources.

Outputs the 16 Vatican II documents from vatican.va in:
- Latin reference Markdown
- French working-translation Markdown
- raw official HTML for both languages
- a JSON manifest with URLs, checksums and note markers
- an annotations/corrections ledger
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import time
import urllib.request
from dataclasses import dataclass
from pathlib import Path


# NOTE MIGRATION 2026-07-10 : le corpus source Vatican II vit desormais sous
# sources/magistere/vatican2/ (ADR-0003). Les fichiers francais portent le suffixe _fr.
# Ce script de construction (one-shot, deja execute) a ete repointe en consequence.
ROOT = Path("modernisme/04-analyses/vatican2")
SRC = Path("sources/magistere/vatican2")
HTML_LT = SRC / "html-vatican-va-lt"
HTML_FR = SRC / "html-vatican-va-fr"
LATIN = SRC / "langue-reference-latin"
FRENCH = SRC / "traduction-travail-fr"


@dataclass(frozen=True)
class Doc:
    n: str
    code: str
    title: str
    doc_type: str
    date: str
    slug: str
    french_desc: str


DOCS = [
    Doc("01", "SC", "Sacrosanctum Concilium", "const", "19631204", "sacrosanctum-concilium", "Constitution sur la liturgie"),
    Doc("02", "IM", "Inter Mirifica", "decree", "19631204", "inter-mirifica", "Decret sur les moyens de communication sociale"),
    Doc("03", "LG", "Lumen Gentium", "const", "19641121", "lumen-gentium", "Constitution dogmatique sur l'Eglise"),
    Doc("04", "OE", "Orientalium Ecclesiarum", "decree", "19641121", "orientalium-ecclesiarum", "Decret sur les Eglises orientales catholiques"),
    Doc("05", "UR", "Unitatis Redintegratio", "decree", "19641121", "unitatis-redintegratio", "Decret sur l'oecumenisme"),
    Doc("06", "CD", "Christus Dominus", "decree", "19651028", "christus-dominus", "Decret sur la charge pastorale des eveques"),
    Doc("07", "PC", "Perfectae Caritatis", "decree", "19651028", "perfectae-caritatis", "Decret sur la renovation de la vie religieuse"),
    Doc("08", "OT", "Optatam Totius", "decree", "19651028", "optatam-totius", "Decret sur la formation des pretres"),
    Doc("09", "GE", "Gravissimum Educationis", "decl", "19651028", "gravissimum-educationis", "Declaration sur l'education chretienne"),
    Doc("10", "NA", "Nostra Aetate", "decl", "19651028", "nostra-aetate", "Declaration sur les religions non chretiennes"),
    Doc("11", "DV", "Dei Verbum", "const", "19651118", "dei-verbum", "Constitution dogmatique sur la Revelation divine"),
    Doc("12", "AA", "Apostolicam Actuositatem", "decree", "19651118", "apostolicam-actuositatem", "Decret sur l'apostolat des laics"),
    Doc("13", "DH", "Dignitatis Humanae", "decl", "19651207", "dignitatis-humanae", "Declaration sur la liberte religieuse"),
    Doc("14", "AG", "Ad Gentes", "decree", "19651207", "ad-gentes", "Decret sur l'activite missionnaire de l'Eglise"),
    Doc("15", "PO", "Presbyterorum Ordinis", "decree", "19651207", "presbyterorum-ordinis", "Decret sur le ministere et la vie des pretres"),
    Doc("16", "GS", "Gaudium et Spes", "const", "19651207", "gaudium-et-spes", "Constitution pastorale sur l'Eglise dans le monde de ce temps"),
]


def url(doc: Doc, lang: str) -> str:
    return (
        "https://www.vatican.va/archive/hist_councils/ii_vatican_council/"
        f"documents/vat-ii_{doc.doc_type}_{doc.date}_{doc.slug}_{lang}.html"
    )


def fetch(u: str, dest: Path) -> bytes:
    if dest.exists() and dest.stat().st_size:
        return dest.read_bytes()
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=60).read()
    dest.write_bytes(data)
    time.sleep(0.15)
    return data


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def decode_html(data: bytes) -> str:
    for enc in ("utf-8", "iso-8859-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", "ignore")


def body_html(data: bytes) -> bytes:
    raw = decode_html(data)
    # vatican.va pages are not fully uniform. Preserve broad body context but
    # strip navigation before Markdown conversion when possible.
    patterns = [
        r"<td[^>]*align=[\"']left[\"'][^>]*height=[\"']50[\"'][^>]*.*?</td>\s*</tr>",
        r"<div id=[\"']corpo[\"'][^>]*>(.*?)</div>",
        r"<body[^>]*>(.*?)</body>",
    ]
    for pat in patterns:
        m = re.search(pat, raw, re.S | re.I)
        if m:
            return m.group(0).encode("utf-8", "ignore")
    return data


def html_to_markdown(data: bytes) -> str:
    proc = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm+footnotes"],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    text = proc.stdout.decode("utf-8", "ignore")
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip()


def trim_vatican_markdown(text: str) -> str:
    # Drop the language-switcher block when pandoc keeps it at the top.
    text = re.sub(r"^\\?\[\[AR\].*?\[ZH\][^\n]*\]\s*", "", text, flags=re.S)
    # Remove common navigation tails while preserving official notes.
    tail_markers = ["© Copyright", "Copyright - Libreria", "The Holy See"]
    for marker in tail_markers:
        pos = text.find(marker)
        if pos > 3000:
            text = text[:pos]
            break
    return text.strip()


def note_markers(text: str) -> int:
    markers = set(re.findall(r"\[(?:\d+|[a-z])\]", text))
    markers |= set(re.findall(r"\((?:\d{1,3}|[a-z])\)", text))
    footnotes = set(re.findall(r"\[\^(?:\d+|[a-zA-Z0-9_-]+)\]", text))
    return len(markers | footnotes)


def write_doc(doc: Doc, lang: str, title_lang: str, html_dir: Path, out_dir: Path) -> dict:
    u = url(doc, lang)
    html_path = html_dir / f"{doc.n}-{doc.slug}_{lang}.html"
    data = fetch(u, html_path)
    body = body_html(data)
    md_body = trim_vatican_markdown(html_to_markdown(body))
    out = out_dir / f"{doc.n}-{doc.slug}_{lang}.md"
    header = f"""# {doc.title}

- Code : {doc.code}
- Date : {doc.date}
- Type : {doc.doc_type}
- Langue de ce fichier : {title_lang}
- Source officielle : {u}
- HTML brut archive : `{html_path}`
- SHA256 HTML : `{sha256(data)}`
- Statut : transcription Markdown depuis la page officielle vatican.va ; aucune correction doctrinale.
- Annotation : les notes et renvois officiels presents dans la page source sont conserves autant que possible par conversion Markdown ; le HTML brut fait foi en cas de doute.

---

"""
    out.write_text(header + md_body + "\n", encoding="utf-8")
    return {
        "n": doc.n,
        "code": doc.code,
        "title": doc.title,
        "type": doc.doc_type,
        "date": doc.date,
        "slug": doc.slug,
        "lang": lang,
        "language_label": title_lang,
        "url": u,
        "html": str(html_path),
        "markdown": str(out),
        "html_bytes": len(data),
        "markdown_chars": len(md_body),
        "sha256_html": sha256(data),
        "note_markers_detected": note_markers(md_body),
    }


def write_ledgers(manifest: list[dict]) -> None:
    latin_rows = [m for m in manifest if m["lang"] == "lt"]
    french_rows = [m for m in manifest if m["lang"] == "fr"]
    by_code = {m["code"]: m for m in latin_rows}

    lines = [
        "# Corpus Vatican II - annotations et correctifs des sources",
        "",
        "Date : 2026-07-09",
        "",
        "Objet : appareil de controle pour les 16 textes de Vatican II recuperes depuis vatican.va.",
        "",
        "## 1. Regles",
        "",
        "- La langue de reference du corpus Vatican II est le latin (`lt`).",
        "- Les fichiers francais sont des traductions de travail.",
        "- Les citations decisives doivent etre verifiees dans le fichier latin et, en cas de doute, dans le HTML brut archive.",
        "- Les conversions Markdown corrigent seulement l'encodage, les espaces insécables et le bruit de navigation ; elles ne modifient pas le texte doctrinal.",
        "- Les notes officielles detectees par conversion sont conservees autant que possible ; le HTML brut fait foi pour les appels de notes et les liens.",
        "",
        "## 2. Correctifs appliques",
        "",
        "| Correctif | Portee | Nature |",
        "|---|---|---|",
        "| Encodage | Tous les HTML Vatican | Decodage UTF-8/ISO-8859-1 selon page source |",
        "| Espaces | Tous les Markdown | Remplacement des espaces insecables par espaces ordinaires |",
        "| Navigation | Tous les Markdown | Suppression des queues de page non documentaires quand detectees |",
        "| Markdown | Tous les Markdown | Conversion via pandoc `html -> gfm+footnotes` |",
        "| Texte doctrinal | Aucun | Pas d'emendation textuelle manuelle |",
        "",
        "## 3. Etat par document",
        "",
        "| N | Code | Titre | Latin ref | FR travail | Notes latin detectees | HTML latin SHA256 |",
        "|---:|---|---|---|---|---:|---|",
    ]
    for fr in french_rows:
        lt = by_code[fr["code"]]
        lines.append(
            f"| {lt['n']} | {lt['code']} | {lt['title']} | `{lt['markdown']}` | "
            f"`{fr['markdown']}` | {lt['note_markers_detected']} | `{lt['sha256_html'][:12]}...` |"
        )
    lines += [
        "",
        "## 4. Points de vigilance",
        "",
        "- Le compteur de notes est un controle technique, pas une garantie philologique exhaustive.",
        "- Les fichiers Markdown servent a la lecture et a la recherche plein texte.",
        "- Le HTML officiel archive est conserve pour verifier les notes, appels, titres et ruptures de paragraphes.",
        "- Toute correction manuelle future doit etre ajoutee dans cette page avec date, fichier, passage, ancien et nouveau libelle.",
    ]
    (SRC / "ANNOTATIONS-ET-CORRECTIFS-VATICAN2-SOURCES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    ref_lines = [
        "# Corpus Vatican II - langues de reference",
        "",
        "Date : 2026-07-09",
        "",
        "| N | Code | Document | Langue de reference | Traduction de travail | Source latine officielle |",
        "|---:|---|---|---|---|---|",
    ]
    for fr in french_rows:
        lt = by_code[fr["code"]]
        ref_lines.append(
            f"| {lt['n']} | {lt['code']} | {lt['title']} | `{lt['markdown']}` | `{fr['markdown']}` | {lt['url']} |"
        )
    (SRC / "LANGUES-REFERENCE-VATICAN2.md").write_text("\n".join(ref_lines) + "\n", encoding="utf-8")


def main() -> None:
    for d in (HTML_LT, HTML_FR, LATIN, FRENCH):
        d.mkdir(parents=True, exist_ok=True)
    manifest = []
    for doc in DOCS:
        latin = write_doc(doc, "lt", "latin, langue de reference", HTML_LT, LATIN)
        french = write_doc(doc, "fr", "francais, traduction de travail", HTML_FR, FRENCH)
        manifest.extend([latin, french])
        print(f"{doc.n} {doc.code} lt={latin['markdown_chars']} fr={french['markdown_chars']}")

    (ROOT / "manifest-vatican2-reference-sources.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    write_ledgers(manifest)


if __name__ == "__main__":
    main()
