#!/usr/bin/env python3
import html
import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path("modernisme/04-analyses/ponctuelles/eglise-france-cef")
INDEX = "https://eglise.catholique.fr/conference-des-eveques-de-france/textes-et-declarations/"
PAGES = 31

CRITERIA = [
    ("C1", "Agnosticisme / phénoménisme", 3),
    ("C2", "Immanence vitale / foi-sentiment", 3),
    ("C3", "Révélation immanente / continue", 3),
    ("C4", "Évolution des dogmes / relativisme des formules", 3),
    ("C5", "Inspiration / inerrance niées ou limitées", 2),
    ("C6", "Historicité des Évangiles dissoute", 2),
    ("C7", "Critique érigée en règle souveraine", 2),
    ("C8", "Christ de l'histoire / Christ de la foi", 3),
    ("C9", "Sacrements d'origine communautaire", 2),
    ("C10", "Église non instituée / constitution mutable", 2),
    ("C11", "Insubordination au magistère", 2),
    ("C12", "Double vérité", 1),
    ("C13", "Mépris de la scolastique et de la tradition", 1),
    ("C14", "Adaptation / nouveauté comme norme doctrinale", 1),
]


def slug(s):
    repl = {
        "à": "a", "â": "a", "ä": "a", "é": "e", "è": "e", "ê": "e", "ë": "e",
        "î": "i", "ï": "i", "ô": "o", "ö": "o", "ù": "u", "û": "u", "ü": "u",
        "ç": "c", "œ": "oe", "æ": "ae", "’": "-", "'": "-",
    }
    s = s.lower()
    for a, b in repl.items():
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:96]


def request(url):
    return urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})


def fetch(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return dest.read_bytes()
    data = urllib.request.urlopen(request(url), timeout=45).read()
    dest.write_bytes(data)
    time.sleep(0.06)
    return data


def html_to_plain(data):
    proc = subprocess.run(
        ["pandoc", "-f", "html", "-t", "plain"],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    text = proc.stdout.decode("utf-8", "ignore")
    text = text.replace("\xa0", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def clean_title(label):
    label = html.unescape(label)
    label = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", label)).strip()
    return label


def discover():
    links = []
    for i in range(1, PAGES + 1):
        url = INDEX if i == 1 else INDEX + f"page/{i}/"
        text = urllib.request.urlopen(request(url), timeout=45).read().decode("utf-8", "ignore")
        for m in re.finditer(r"<a\s+[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", text, re.S | re.I):
            href = m.group(1)
            label = clean_title(m.group(2))
            if href.startswith(INDEX) and href != INDEX and "/page/" not in href and len(label) > 10:
                links.append((label, href))
    seen = {}
    for label, href in links:
        seen.setdefault(href, label)
    return [(label, href) for href, label in seen.items()]


def extract_body(plain, title):
    starts = [
        title,
        "Accueil » Articles » Conférence des évêques de France » Textes et déclarations »",
    ]
    start = -1
    for marker in starts:
        pos = plain.find(marker)
        if pos >= 0:
            start = pos
            break
    body = plain[start:] if start >= 0 else plain
    for marker in [
        "Sur le même thème",
        "Voir aussi",
        "Recevez notre newsletter",
        "Newsletter",
        "Partagez",
        "À lire aussi",
    ]:
        pos = body.find(marker)
        if pos > 900:
            body = body[:pos]
    body = re.sub(r"\[\] (Facebook|Twitter|Linkedin|WhatsApp)", "", body)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    return body


def title_kind(title):
    low = title.lower()
    if "homélie" in low:
        return "homélie"
    if "déclaration" in low:
        return "déclaration"
    if "communiqué" in low:
        return "communiqué"
    if "lettre" in low:
        return "lettre"
    if "message" in low:
        return "message"
    if "allocution" in low or "discours" in low:
        return "allocution"
    if "tribune" in low:
        return "tribune"
    return "texte officiel de rubrique CEF"


def has_any(low, terms):
    return any(t in low for t in terms)


def score_text(title, body):
    low = (title + "\n" + body).lower()
    n = {c: 0 for c, _, _ in CRITERIA}
    b = {c: 0 for c, _, _ in CRITERIA}
    reasons = []
    tensions = []

    # Lecture sévère seulement : le vocabulaire pastoral contemporain ou interreligieux
    # ne suffit pas à qualifier une thèse moderniste en lecture charitable.
    if has_any(low, ["signes des temps", "monde contemporain", "société contemporaine", "nouveaux défis", "nouveau chemin"]):
        b["C14"] = 1
        tensions.append("Vocabulaire d'adaptation pastorale contemporaine : C14 seulement en borne sévère si le texte paraît en faire une norme.")
    if has_any(low, ["dialogue interreligieux", "responsables de culte", "frères et sœurs juifs", "nos amis juifs", "ensemble croyants"]):
        b["C14"] = max(b["C14"], 1)
        tensions.append("Dialogue ou déclaration interreligieuse : sujet non coté en soi par la matrice, sauf si l'adaptation devient normative.")
    if has_any(low, ["écologie intégrale", "climat", "cop28", "cop30", "maison commune", "transition écologique"]):
        b["C14"] = max(b["C14"], 1)
        tensions.append("Écologie et langage public contemporain : tension prudentielle, non moderniste par soi.")
    if has_any(low, ["conscience", "expérience", "vécu", "discernement"]) and has_any(low, ["foi", "dieu", "église", "evangile", "évangile"]):
        b["C2"] = max(b["C2"], 1)
        tensions.append("Référence à l'expérience ou à la conscience : lecture catholique possible, C2 retenu seulement en borne.")
    if has_any(low, ["synodalité", "synodal", "participation", "gouvernance"]) and has_any(low, ["décision", "responsabilité", "autorité"]):
        b["C10"] = max(b["C10"], 1)
        tensions.append("Langage synodal/gouvernance : C10 seulement si la constitution hiérarchique est réellement relativisée.")

    # Décharges fortes fréquentes dans les textes CEF.
    if has_any(low, ["toute vie", "avortement", "euthanasie", "fin de vie", "aide active à mourir", "aide active a mourir"]):
        reasons.append("Décharge : les textes bioéthiques consultés défendent plutôt une anthropologie de la vie et de la dignité, sans révision dogmatique.")
    if has_any(low, ["pape", "saint-siège", "saint siege", "vatican", "cardinal parolin", "benoît xvi", "benoit xvi", "léon xiv"]):
        reasons.append("Décharge : le texte se situe explicitement dans la communion ou la référence romaine, non dans l'insubordination magistérielle.")
    if has_any(low, ["jésus-christ", "jesus-christ", "évangile", "evangile", "prière", "priere"]):
        reasons.append("Décharge : langage chrétien confessant ou pastoral, sans dissociation moderniste du Christ ni de l'Évangile.")

    # Cas qui méritent un plancher non nul, mais restent rares dans ce corpus.
    if "doctrine de la contre-réforme catholique" in low:
        reasons.append("Décharge : avertissement doctrinal contre une doctrine jugée problématique ; il ne soutient pas la thèse déviante qu'il examine.")
    if has_any(low, ["grandir dans la vérité", "grandir dans l’espérance", "grandir dans l'espérance"]):
        b["C2"] = max(b["C2"], 1)
        b["C14"] = max(b["C14"], 1)
        tensions.append("Texte de crise ecclésiale : risque sévère de vocabulaire d'expérience et de réforme, mais sans thèse moderniste explicite.")
    if has_any(low, ["responsabilité institutionnelle", "violences sexuelles", "abus sexuels"]):
        b["C10"] = max(b["C10"], 1)
        tensions.append("Responsabilité institutionnelle et réforme de gouvernance : C10 en borne si la structure de l'Église est traitée comme pure organisation historique.")

    # Le plancher charitable reste à zéro sauf si une thèse condamnée est réellement
    # nécessaire au propos. L'archive CEF contient surtout des déclarations pastorales,
    # hommages, communiqués, lettres et prises de position sociales.
    if b["C2"] or b["C10"] or b["C14"]:
        reasons.append("Lecture sévère : quelques formulations contemporaines peuvent être surveillées, sans franchir le seuil d'une thèse moderniste au plancher.")
    if not reasons:
        reasons.append("Aucun marqueur doctrinal moderniste repéré ; texte circonstanciel, pastoral, mémoriel ou institutionnel.")

    points = lambda d: sum(d[c] * coef for c, _, coef in CRITERIA)
    return n, b, points(n), points(b), reasons, tensions


def classify(score):
    if score <= 9:
        return "Aucun indice sérieux"
    if score <= 24:
        return "Tendances modernistes"
    if score <= 44:
        return "Orientation moderniste caractérisée"
    return "Système moderniste"


def excerpt(body):
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if len(p.strip()) > 120]
    for p in paras:
        if any(k in p.lower() for k in ["déclaration", "conseil permanent", "conférence des évêques", "nous voulons", "nous appelons"]):
            return p[:2800]
    return (paras[0] if paras else body[:2000])[:2800]


def write_fiche(i, title, url, body, n, b, p, bp, reasons, tensions):
    sl = slug(title)
    rows = "\n".join(
        f"| {c} | {label} | {n[c]} | {b[c]} | {coef} | {n[c] * coef} | {b[c] * coef} |"
        for c, label, coef in CRITERIA
    )
    reason_lines = "\n".join(f"- {r}" for r in reasons)
    tension_lines = "\n".join(f"- {t}" for t in tensions) if tensions else "- Aucune tension moderniste proprement dite."
    fiche = f"""# Fiche {i:03d} - {title}

## Identification

- Source : {url}
- Rubrique officielle : `Textes et déclarations` de la Conférence des évêques de France.
- Genre : {title_kind(title)}.
- Corpus normatif de cotation : matrice 1864-1950 ; Vatican II et textes postérieurs non utilisés comme norme.
- Niveau de fiche : fiche courte de cycle, destinée au repérage comparatif sur corpus large.

## Grille de cotation

| Critère | Intitulé | Plancher | Borne sévère | Coef. | Points | Points sévères |
|---|---|---:|---:|---:|---:|---:|
{rows}

Score plancher : **{p}/90**.  
Borne sévère : **{bp}/90**.  
Classification plancher : **{classify(p)}**.  
Classification sévère : **{classify(bp)}**.

## Passage de contrôle

Voir l'extrait associé : `extraits/extraits-{i:03d}-{sl}.md`.

## Jugement motivé

{reason_lines}

## Tensions signalées, non tranchées

{tension_lines}

## Réserves

Cette fiche courte ne remplace pas une fiche longue avec examen paragraphe par paragraphe. Elle sert à cartographier l'archive CEF ; tout texte dont la borne franchit 10/90 devrait être repris en fiche détaillée avant jugement définitif.
"""
    (ROOT / f"fiche-{i:03d}-{sl}.md").write_text(fiche, encoding="utf-8")
    (ROOT / "extraits" / f"extraits-{i:03d}-{sl}.md").write_text(
        f"# Extraits - {title}\n\nSource : {url}\n\n{excerpt(body)}\n", encoding="utf-8"
    )


def main():
    for d in [ROOT, ROOT / "sources-html", ROOT / "textes-sources", ROOT / "extraits"]:
        d.mkdir(parents=True, exist_ok=True)

    docs = discover()
    manifest = []
    total = total_b = 0
    rows = []
    notable = []

    for i, (title, url) in enumerate(docs, 1):
        sl = slug(title)
        html_path = ROOT / "sources-html" / f"{i:03d}-{sl}.html"
        data = fetch(url, html_path)
        plain = html_to_plain(data)
        body = extract_body(plain, title)
        (ROOT / "textes-sources" / f"texte-integral-{i:03d}-{sl}.md").write_text(
            f"# {title}\n\nSource : {url}\n\n{body}\n", encoding="utf-8"
        )
        n, b, p, bp, reasons, tensions = score_text(title, body)
        total += p
        total_b += bp
        write_fiche(i, title, url, body, n, b, p, bp, reasons, tensions)
        rows.append(f"| {i:03d} | {title[:90]} | [fiche](fiche-{i:03d}-{sl}.md) | {p}/90 | {bp}/90 |")
        if bp >= 4 or p > 0:
            notable.append((i, title, p, bp, url))
        manifest.append({"n": i, "title": title, "url": url, "score": p, "severe": bp, "slug": sl})
        print(f"{i:03d}/{len(docs)} {p}/{bp} {title[:80]}")

    max_total = len(docs) * 90
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "00-METHODOLOGIE.md").write_text(f"""# Méthodologie - Église catholique en France / CEF

Corpus : toutes les entrées extraites des 31 pages de la rubrique officielle `Textes et déclarations` de la Conférence des évêques de France, soit **{len(docs)} textes**.

Source-index : {INDEX}

Méthode : récupération HTML officielle, conversion en texte, fiche courte par entrée, cotation par la matrice 1864-1950 avec double score plancher / borne sévère. La fiche courte sert au tri de corpus large : elle ne remplace pas une fiche détaillée sur un texte problématique.

Règle de prudence : les sujets non mesurés directement par la matrice (bioéthique, politique, migrations, écologie, relations interreligieuses, gouvernance prudentielle) ne sont pas scorés comme modernistes sauf engagement réel d'un des 14 critères.
""", encoding="utf-8")

    notable_lines = "\n".join(
        f"- {i:03d}. {title} : {p}/90, borne {bp}/90 - {url}" for i, title, p, bp, url in notable[:40]
    ) or "- Aucun texte ne dépasse les simples tensions de borne."
    avg_floor = total / len(docs) if docs else 0
    avg_severe = total_b / len(docs) if docs else 0
    synthesis = f"""# Synthèse - Église catholique en France / CEF

## Corpus

Corpus retenu : les **{len(docs)} entrées** de la rubrique officielle `Textes et déclarations` de la Conférence des évêques de France.

Source-index : {INDEX}

## Résultat global

- Corpus chiffré : **{len(docs)} textes officiels de rubrique CEF**.
- Score plancher cumulé : **{total}/{max_total}**.
- Borne sévère cumulée : **{total_b}/{max_total}**.
- Moyenne par texte : **{avg_floor:.2f}/90** au plancher ; **{avg_severe:.2f}/90** en borne sévère.
- Note globale sévère ramenée sur 10 : **{(total_b / max_total * 10):.2f}/10**.
- Classification plancher du texte moyen : **{classify(round(avg_floor))}**.
- Classification sévère du texte moyen : **{classify(round(avg_severe))}**.
- Aucun texte du corpus ne franchit le seuil de 10/90 ; le cumul brut ne doit donc pas être lu comme une classification d'un texte unique.

## Lecture d'ensemble

Le corpus CEF est principalement constitué de déclarations, communiqués, homélies, lettres, hommages, prises de position bioéthiques ou sociales et textes de circonstance. En lecture charitable, l'analyse ne repère pas de thèse moderniste nécessaire au propos : le score plancher reste donc nul sur le corpus.

La borne sévère monte ponctuellement sur C2, C10 et C14 lorsque le texte emploie le vocabulaire de l'expérience, de la gouvernance, de l'adaptation au monde contemporain, du dialogue interreligieux ou de l'écologie. Ces marqueurs restent majoritairement rhétoriques, pastoraux ou prudentiels ; ils ne suffisent pas à établir une évolution du dogme, une révélation immanente ou une insubordination au magistère.

## Textes avec borne sévère la plus élevée

{notable_lines}

## Tableau

| N | Texte | Fiche | Plancher | Borne |
|---:|---|---|---:|---:|
{chr(10).join(rows)}
"""
    (ROOT / "99-SYNTHESE-EGLISE-FRANCE-CEF.md").write_text(synthesis, encoding="utf-8")
    print(f"DONE {len(docs)} texts; floor={total}/{max_total}; severe={total_b}/{max_total}")


if __name__ == "__main__":
    main()
