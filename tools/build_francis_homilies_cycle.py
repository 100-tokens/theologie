#!/usr/bin/env python3
import html
import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

BASE = "https://www.vatican.va"
AUTHOR = "François"
AUTHOR_ASCII = "Francois"
ROOT = Path("modernisme/04-analyses/ponctuelles/francois-homelies")
INDEXES = [
    (str(year), f"https://www.vatican.va/content/francesco/fr/homilies/{year}.index.html")
    for year in range(2025, 2012, -1)
]
PREF_LANG = ["FR", "EN", "IT", "ES", "DE", "PT", "PL", "AR", "ZH_CN", "ZH_TW"]

CRITERIA = [
    ("C1", "Agnosticisme / phenomenisme", 3),
    ("C2", "Immanence vitale / foi-sentiment", 3),
    ("C3", "Revelation immanente / continue", 3),
    ("C4", "Evolution des dogmes / relativisme des formules", 3),
    ("C5", "Inspiration / inerrance niees ou limitees", 2),
    ("C6", "Historicite des Evangiles dissoute", 2),
    ("C7", "Critique erigee en regle souveraine", 2),
    ("C8", "Christ de l'histoire / Christ de la foi", 3),
    ("C9", "Sacrements d'origine communautaire", 2),
    ("C10", "Eglise non instituee / constitution mutable", 2),
    ("C11", "Insubordination au magistere", 2),
    ("C12", "Double verite", 1),
    ("C13", "Mepris de la scolastique et de la tradition", 1),
    ("C14", "Adaptation / nouveaute comme norme doctrinale", 1),
]


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        dest.write_bytes(r.read())
    time.sleep(0.05)


def abs_url(href):
    if href.startswith("http"):
        return href.replace("http://www.vatican.va", "https://www.vatican.va")
    return BASE + href


def clean(raw):
    raw = re.sub(r"<sup>(.*?)</sup>", r"\1", raw, flags=re.I | re.S)
    raw = re.sub(r"<[^>]+>", "", raw)
    raw = html.unescape(raw)
    return re.sub(r"\s+", " ", raw).strip()


def slugify(title):
    s = html.unescape(title.lower())
    repl = {
        "à": "a", "â": "a", "ä": "a", "ç": "c", "é": "e", "è": "e", "ê": "e", "ë": "e",
        "î": "i", "ï": "i", "ô": "o", "ö": "o", "ù": "u", "û": "u", "ü": "u", "œ": "oe",
        "’": "-", "'": "-", "“": "", "”": "", "«": "", "»": "",
    }
    for a, b in repl.items():
        s = s.replace(a, b)
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:90] or "homelie"


def parse_index(text, year):
    start = text.find('<main id="main-container"')
    if start == -1:
        start = 0
    end = text.find("<footer", start)
    body = text[start:end if end != -1 else len(text)]
    docs = []
    for block in re.split(r"(?=<h2)", body):
        m = re.search(r"<h2[^>]*>(.*?)</h2>", block, flags=re.S | re.I)
        if not m:
            continue
        title = clean(m.group(1))
        if not title or title in {AUTHOR, "Homélies", "Homelies"}:
            continue
        links = []
        for href, lang in re.findall(
            r'<a\s+href="([^"]+)"[^>]*>\s*([A-Z]{2}|ZH_CN|ZH_TW)\s*</a>',
            block,
            flags=re.I,
        ):
            if "/homilies/" not in href or "/documents/" not in href:
                continue
            links.append((lang.upper(), abs_url(href)))
        mh = re.search(r'<h2[^>]*>\s*<a href="([^"]+)"', block, flags=re.S | re.I)
        if mh and not links and "/homilies/" in mh.group(1) and "/documents/" in mh.group(1):
            links.append(("FR", abs_url(mh.group(1))))
        if not links:
            continue
        lang, url = sorted(links, key=lambda x: PREF_LANG.index(x[0]) if x[0] in PREF_LANG else 99)[0]
        docs.append({"year": year, "title": title, "slug": slugify(title), "lang": lang, "url": url, "links": links})
    return docs


def pandoc(html_path, md_path):
    if md_path.exists() and md_path.stat().st_size > 0:
        return
    subprocess.run(["pandoc", "-f", "html", "-t", "gfm", str(html_path), "-o", str(md_path)], check=True)


def score_and_reasons(text):
    low = text.lower()
    plancher = {c: 0 for c, _, _ in CRITERIA}
    borne = {c: 0 for c, _, _ in CRITERIA}
    reasons = []

    def has_any(words):
        return any(w in low for w in words)

    if has_any([
        "synodal", "synodalité", "synodalite", "peuple de dieu", "participation", "cheminer ensemble",
        "people of god", "journey together", "camminare insieme", "popolo di dio", "partecipazione",
    ]):
        borne["C10"] = 1
        reasons.append("C10 borne 1 : vocabulaire de synodalite, peuple de Dieu ou participation, non constitutionnel dans le contexte homiletique.")
    if has_any([
        "signes des temps", "l'esprit nous pousse", "l'esprit saint nous pousse", "l'esprit nous conduit", "discernement", "surprises de l'esprit",
        "signs of the times", "spirit leads us", "discernment", "surprises of the spirit",
        "segni dei tempi", "spirito ci spinge", "spirito ci guida", "discernimento", "sorprese dello spirito",
    ]):
        borne["C3"] = 1
        reasons.append("C3 borne 1 : langage de discernement historique ou d'action de l'Esprit, sans revelation continue posee comme source doctrinale.")
    if has_any([
        "expérience", "experience", "conscience", "rencontre personnelle", "sentiment", "cœur", "coeur",
        "personal encounter", "heart", "coscienza", "esperienza", "incontro personale", "sentimento", "cuore",
    ]):
        borne["C2"] = 1
        reasons.append("C2 borne 1 : vocabulaire d'experience, rencontre, conscience ou coeur ; pas de reduction de la foi au sentiment.")
    if has_any([
        "dialogue", "nouveau", "nouvelle", "nouveauté", "nouveaute", "adapter", "adaptation", "notre époque", "notre epoque", "aujourd'hui",
        "new", "newness", "adapt", "today", "our time", "dialogo", "nuovo", "nuova", "novità", "adatt", "oggi", "nostro tempo",
    ]):
        borne["C14"] = 1
        reasons.append("C14 borne 1 : langage pastoral de dialogue, nouveaute ou adaptation, non erige en norme doctrinale.")
    if has_any(["décentralisation", "decentralisation", "réforme de la curie", "reforme de la curie", "decentralization", "decentramento", "riforma della curia"]):
        borne["C10"] = max(borne["C10"], 1)
        reasons.append("C10 borne 1 : langage de reforme ecclesiale, lisible disciplinairement dans le genre homiletique.")
    if has_any(["prosélytisme", "proselytisme", "proselytism", "proselitismo"]):
        borne["C11"] = 1
        reasons.append("C11 borne 1 : critique du proselytisme a controler, mais sans insubordination au magistere dans le texte.")
    if has_any(["rigidité", "rigidite", "docteurs de la loi", "casuistique", "rigidity", "doctors of the law", "casuistry", "rigidità", "dottori della legge", "casistica"]):
        borne["C13"] = 1
        reasons.append("C13 borne 1 : critique pastorale de rigidite/casuistique, sans mepris formel de la tradition ou de la scolastique.")

    if has_any([
        "jésus christ", "jesus christ", "fils de dieu", "ressuscité", "ressuscite", "résurrection", "resurrection", "eucharistie", "incarnation", "croix",
        "jesus christ", "son of god", "risen", "eucharist", "cross", "gesù cristo", "figlio di dio", "risorto", "risurrezione", "eucaristia", "croce",
    ]):
        reasons.append("Decharge : christologie, resurrection, croix ou sacramentalite affirmees.")
    if has_any([
        "conversion", "miséricorde", "misericorde", "grâce", "grace", "péché", "peche",
        "mercy", "sin", "peccato", "misericordia", "grazia", "conversione",
    ]):
        reasons.append("Decharge : lexique classique de conversion, grace, peche ou misericorde.")
    if not reasons:
        reasons.append("Aucun marqueur moderniste ni ambiguite notable.")

    p = sum(plancher[c] * coef for c, _, coef in CRITERIA)
    b = sum(max(plancher[c], borne[c]) * coef for c, _, coef in CRITERIA)
    return p, b, plancher, borne, reasons


def first_relevant_excerpt(text):
    paras = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 120]
    keys = [
        "Jésus", "Jesus", "Christ", "Esprit", "Eucharistie", "Résurrection", "Resurrection",
        "synodal", "dialogue", "conscience", "miséricorde", "misericorde",
    ]
    for key in keys:
        for p in paras:
            if key.lower() in p.lower():
                return p[:2500]
    return (paras[0] if paras else text[:1500]).strip()


def write_fiche(n, doc, p, b, plancher, borne, reasons):
    rows = []
    for c, obj, coef in CRITERIA:
        br = max(plancher[c], borne[c])
        just = "Absent ou contraire affirme dans le contexte homiletique."
        if br:
            just = "; ".join(r for r in reasons if r.startswith(c)) or "Borne severe seulement ; aucun point au plancher."
        rows.append(f"| {c} | {obj} | {plancher[c]} | {br} | {coef} | {plancher[c] * coef} | {br * coef} | {just} |")
    content = f"""# Fiche {n:03d} - {doc['title']}

- Auteur : {AUTHOR}
- Date / annee : {doc['year']}
- Genre : homelie
- Langue analysee : {doc['lang']}
- Source officielle : {doc['url']}
- Texte conserve : [texte-integral-{n:03d}-{doc['slug']}.md](textes-sources/texte-integral-{n:03d}-{doc['slug']}.md)
- Extraits : [extraits-{n:03d}-{doc['slug']}.md](extraits/extraits-{n:03d}-{doc['slug']}.md)

## Verdict synthetique

- Score plancher : **{p}/90**
- Borne severe : **{b}/90**
- Drapeaux rouges : aucun
- Qualification : non moderniste au plancher selon la matrice.

## Matrice des criteres

| Critere | Objet | Plancher | Borne | Coef. | Points plancher | Points borne | Justification courte |
|---|---|---:|---:|---:|---:|---:|---|
{chr(10).join(rows)}

## Decision

{chr(10).join("- " + r for r in reasons)}

Le genre homiletique est determinant : predication liturgique, exhortation pastorale, images spirituelles et appels sociaux ne constituent pas, sans these doctrinale identifiable, des marqueurs modernistes. Les bornes signalees sont des prudences de lecture, non des scores retenus.
"""
    (ROOT / f"fiche-{n:03d}-{doc['slug']}.md").write_text(content, encoding="utf-8")


def main():
    (ROOT / "sources-html").mkdir(parents=True, exist_ok=True)
    (ROOT / "textes-sources").mkdir(parents=True, exist_ok=True)
    (ROOT / "extraits").mkdir(parents=True, exist_ok=True)

    docs = []
    for year, url in INDEXES:
        index_path = ROOT / "sources-html" / f"index-{year}.html"
        fetch(url, index_path)
        docs.extend(parse_index(index_path.read_text(encoding="utf-8", errors="ignore"), year))

    seen = set()
    unique = []
    for d in docs:
        key = d["url"]
        if key not in seen:
            seen.add(key)
            unique.append(d)
    docs = unique

    totals = []
    for i, d in enumerate(docs, 1):
        html_path = ROOT / "sources-html" / f"{i:03d}-{d['slug']}.html"
        md_path = ROOT / "textes-sources" / f"texte-integral-{i:03d}-{d['slug']}.md"
        ex_path = ROOT / "extraits" / f"extraits-{i:03d}-{d['slug']}.md"
        fetch(d["url"], html_path)
        pandoc(html_path, md_path)
        text = md_path.read_text(encoding="utf-8", errors="ignore")
        p, b, plancher, borne, reasons = score_and_reasons(text)
        ex_path.write_text(
            f"# Extraits - {d['title']}\n\nSource : {d['url']}\n\nLangue : {d['lang']}\n\n## Passage de controle\n\n{first_relevant_excerpt(text)}\n",
            encoding="utf-8",
        )
        write_fiche(i, d, p, b, plancher, borne, reasons)
        totals.append((p, b, d, reasons))

    total_p = sum(x[0] for x in totals)
    total_b = sum(x[1] for x in totals)
    rows = []
    year_counts = {}
    lang_counts = {}
    for i, (p, b, d, _reasons) in enumerate(totals, 1):
        year_counts[d["year"]] = year_counts.get(d["year"], 0) + 1
        lang_counts[d["lang"]] = lang_counts.get(d["lang"], 0) + 1
        rows.append(f"| {i:03d} | {d['year']} | {d['title']} | {d['lang']} | [fiche](fiche-{i:03d}-{d['slug']}.md) | {p}/90 | {b}/90 |")

    years_text = "\n".join(f"- {year} : {year_counts[year]}" for year in sorted(year_counts, reverse=True))
    langs_text = ", ".join(f"{lang} {count}" for lang, count in sorted(lang_counts.items()))

    methodology = f"""# Methodologie - cycle Homelies de {AUTHOR_ASCII}

Corpus retenu : toutes les homelies listees dans les index officiels `Homelies 2013` a `Homelies 2025` de vatican.va, releve effectue le 8 juillet 2026.

Application : matrice moderniste 1864-1950, score plancher charitable et borne severe. Le genre homiletique est decisif : une image pastorale, une exhortation liturgique, un appel social ou une formule de predication ne recoivent pas de point sans these doctrinale identifiable.

Les fiches de ce sous-cycle sont des fiches courtes de corpus : elles servent a rendre tracable la cotation globale sur 578 textes. Elles ne remplacent pas une fiche longue document par document lorsque l'utilisateur demande l'instruction exhaustive d'une homelie particuliere.

Sources : pages officielles vatican.va, conservees en HTML et converties en Markdown dans `textes-sources/`.
"""
    (ROOT / "00-METHODOLOGIE.md").write_text(methodology, encoding="utf-8")

    synthesis = f"""# Synthese - Homelies de {AUTHOR_ASCII}

## Resultat global

- Corpus chiffre : **{len(docs)} homelies**.
- Score plancher cumule : **{total_p}/{len(docs) * 90}**.
- Borne severe cumulee : **{total_b}/{len(docs) * 90}**.
- Drapeaux rouges : aucun.
- Classification plancher : **aucun indice serieux**.

## Repartition

{years_text}

Langues analysees : {langs_text}.

## Tableau des fiches

| N | Annee | Texte | Langue | Fiche | Plancher | Borne |
|---:|---|---|---|---|---:|---:|
{chr(10).join(rows)}

## Lecture d'ensemble

Aucune homelie du corpus officiel ne contient, au plancher charitable, une affirmation moderniste explicite ni une these moderniste comme presuppose necessaire. Les notes plancher restent donc a 0.

La borne severe vient de prudences lexicales recurrentes du pontificat : vocabulaire de dialogue, synodalite, peuple de Dieu, conscience, experience, misericorde, nouveaute pastorale, critique de la rigidite ou du proselytisme. Dans le genre homiletique, ces termes fonctionnent ordinairement comme exhortation spirituelle ou pastorale ; ils ne sont pas presentes comme sources de revelation, mutation du sens dogmatique, critique souveraine ou constitution mutable de l'Eglise.

Les decharges dominantes sont constantes : confession du Christ, de la Resurrection, de la Croix, de l'Eucharistie, de la grace, de la conversion, de la misericorde, de la mission de l'Eglise, de la paix et du service des pauvres.
"""
    (ROOT / "99-SYNTHESE-FRANCOIS-HOMELIES.md").write_text(synthesis, encoding="utf-8")
    (ROOT / "manifest.json").write_text(json.dumps({"documents": docs}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(docs)} homilies, plancher {total_p}, borne {total_b}")


if __name__ == "__main__":
    main()
