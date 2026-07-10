#!/usr/bin/env python3
import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path("modernisme/04-analyses/ponctuelles/eglise-allemagne-synodaler-weg")
BASE = "https://www.synodalerweg.de/fileadmin/Synodalerweg/Dokumente_Reden_Beitraege/beschluesse-broschueren/"

DOCS = [
    ("SW1", "Préambule - Écouter, apprendre, emprunter de nouveaux chemins", BASE + "SW_Praeambeltext_HoerenlernenneueWegegehen_2023_NEU.pdf"),
    ("SW2", "Texte d'orientation - Sur le chemin de la conversion et du renouveau", BASE + "SW2-Orientierungstext_AufdemWegderUmkehrundderErneuerung_2022_NEU.pdf"),
    ("SW3", "Pouvoir et séparation des pouvoirs dans l'Église", BASE + "SW3-Grundtext_MachtundGewaltenteilunginderKirche_2022_NEU.pdf"),
    ("SW4", "Existence sacerdotale aujourd'hui", BASE + "SW4-Grundtext_Priesterliche-Existenz-heute_NEU.pdf"),
    ("SW5", "Femmes dans les services et ministères de l'Église", BASE + "SW5-Grundtext_Frauen-in-Diensten-und-Aemtern-in-der-Kirche_NEU.pdf"),
    ("SW7", "Participation des fidèles à la nomination de l'évêque diocésain", BASE + "SW7-Handlungstext_EinbeziehungderGlaeubigenindieBestellungdesDioezesanbischofs_NEU.pdf"),
    ("SW8", "Réévaluation magistérielle de l'homosexualité", BASE + "SW8-Handlungstext_Lehramtliche-Neubewertung-von-Homosexualitaet_NEU.pdf"),
    ("SW9", "Règlement fondamental du service ecclésial", BASE + "SW9-Handlungstext_Grundordnung-des-kirchlichen-Dienstes_NEU.pdf"),
    ("SW10", "Renforcer durablement la synodalité - Conseil synodal", BASE + "SW10-Handlungstext_Synodalitaetnachhaltigstaerken_2022.pdf"),
    ("SW11", "Célibat des prêtres - confirmation et ouverture", BASE + "SW11-Handlungstext_Der-Zoelibat-der-Priester_NEU.pdf"),
    ("SW12", "Annonce de l'Évangile par des baptisés et confirmés mandatés", BASE + "SW12-Handlungstext_Verkuendigung_des_Evangeliums_durch_beauftragte_Getaufte_NEU.pdf"),
    ("SW13", "Célébrations de bénédiction pour les couples qui s'aiment", BASE + "SW13-Handlungstext_Segensfeiern-fuer_Paare-die-sich-lieben_NEU.pdf"),
    ("SW14", "Prévention des violences sexualisées", BASE + "SW14-Handlungstext_Praevention_sexualisierter_Gewalt_NEU.pdf"),
    ("SW15", "Rapport à la diversité de genre", BASE + "SW15-Handlungstext_Umgang_mit_geschlechtlicher_Vielfalt_NEU.pdf"),
    ("SW16", "Femmes dans les ministères sacramentels", BASE + "SW16-Handlungstext_Frauen-in-sakramentalen-Aemtern_NEU.pdf"),
]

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
    s = s.lower()
    repl = {"é": "e", "è": "e", "ê": "e", "à": "a", "ç": "c", "ô": "o", "û": "u", "î": "i", "’": "-", "'": "-"}
    for a, b in repl.items():
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:90]


def fetch(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.synodalerweg.de/beschluesse"})
    with urllib.request.urlopen(req, timeout=60) as r:
        dest.write_bytes(r.read())
    time.sleep(0.1)


def pdf_to_text(pdf, txt):
    if txt.exists() and txt.stat().st_size > 0:
        return
    subprocess.run(["pdftotext", "-layout", str(pdf), str(txt)], check=True)


def norm(text):
    text = text.replace("\xad", "")
    text = re.sub(r"-\n", "", text)
    text = re.sub(r"\n+", "\n", text)
    return text


def count_terms(text, terms):
    low = text.lower()
    return {t: low.count(t.lower()) for t in terms}


def score_doc(code, text):
    # Plancher: notes réellement défendables sous lecture charitable.
    n = {c: 0 for c, _, _ in CRITERIA}
    b = {c: 0 for c, _, _ in CRITERIA}
    reasons = []
    tensions = []

    low = text.lower()
    if any(k in low for k in ["neue wege", "anschlussfähig", "zeichen der zeit", "heute", "weiterentwick"]):
        b["C14"] = max(b["C14"], 1)
    if any(k in low for k in ["erfahrung", "lebenswirklichkeit", "realität vieler menschen", "gewissen"]):
        b["C2"] = max(b["C2"], 1)
    if any(k in low for k in ["stimme gottes", "prophetische stimmen", "unterscheidung der geister"]):
        b["C3"] = max(b["C3"], 1)
    if any(k in low for k in ["synodaler rat", "beschlussorgan", "gewaltenteilung", "macht und gewaltenteilung", "decision making"]):
        b["C10"] = max(b["C10"], 1)
    if any(k in low for k in ["römischen", "heiligen stuhl", "weltkirchlich", "lehramt"]):
        # This is usually a decharge, not a charge.
        pass

    # Manual instruction by adopted text. The goal is not lexical scoring:
    # each raise is tied to the specific claim of the document.
    if code == "SW1":
        n["C3"] = 1
        n["C14"] = 1
        reasons += [
            "C3=1 : la voix des victimes est dite lieu où l'on entend la voix admonitrice de Dieu ; lecture prophétique possible, mais langage proche d'une source historique de discernement.",
            "C14=1 : programme de nouveaux chemins et d'adaptation aux questions existentielles contemporaines.",
        ]
    elif code == "SW2":
        n["C2"] = 1
        n["C3"] = 1
        n["C4"] = 1
        n["C14"] = 1
        reasons += [
            "C2=1 : expériences, conscience et réalités de vie servent de lieux théologiques dans le raisonnement.",
            "C3=1 : discernement des signes du temps et écoute de sources historiques avec fonction théologique.",
            "C4=1 : le texte pose une relecture doctrinale dans le cadre d'un renouveau théologique sans toujours reconduire les verrous de continuité de sens.",
            "C14=1 : l'adaptation aux conditions contemporaines est un principe méthodique du texte.",
        ]
    elif code == "SW3":
        n["C10"] = 1
        n["C14"] = 1
        reasons += [
            "C10=1 : importation du schème pouvoir/séparation des pouvoirs dans la constitution pratique de l'Église ; sens disciplinaire disponible, mais ambiguïté ecclésiologique.",
            "C14=1 : standards démocratiques contemporains utilisés comme norme de réforme institutionnelle.",
        ]
    elif code == "SW4":
        n["C4"] = 1
        n["C10"] = 1
        n["C14"] = 1
        reasons += [
            "C4=1 : des questions doctrinalement reçues autour du sacerdoce sont rouvertes dans un cadre de développement pastoral et historique.",
            "C10=1 : le ministère ordonné est partiellement relu depuis les conditions sociologiques présentes.",
            "C14=1 : critère récurrent des conditions pastorales actuelles.",
        ]
    elif code == "SW5":
        n["C4"] = 1
        n["C10"] = 1
        n["C11"] = 1
        n["C14"] = 1
        reasons += [
            "C4=1 : demande de réouverture du discernement sur les ministères et offices à partir d'arguments contemporains.",
            "C10=1 : ambiguïté sur la structure hiérarchique et sacramentelle dans la participation aux ministères.",
            "C11=1 : tension avec des décisions magistérielles déjà reçues, même si le texte formule souvent des demandes adressées à Rome.",
            "C14=1 : nouveauté et égalité contemporaine fonctionnent comme levier théologique.",
        ]
    elif code == "SW7":
        n["C10"] = 1
        reasons.append("C10=1 : participation des fidèles à la nomination épiscopale ; sens consultatif possible, mais tension sur la constitution hiérarchique.")
    elif code == "SW8":
        n["C2"] = 1
        n["C4"] = 2
        n["C11"] = 1
        n["C14"] = 1
        reasons += [
            "C2=1 : expérience et identité vécue fonctionnent comme poids théologique fort.",
            "C4=2 : le texte demande explicitement une réévaluation de l'enseignement magistériel sur l'homosexualité ; la mutation d'une doctrine morale reçue est un présupposé du propos.",
            "C11=1 : demande adressée au magistère, sans rupture formelle d'obéissance.",
            "C14=1 : sciences humaines et langage contemporain imposent une reformulation doctrinale.",
        ]
    elif code == "SW9":
        n["C14"] = 1
        reasons.append("C14=1 : transformation normative du service ecclésial au nom de la crédibilité et des conditions contemporaines ; matière surtout disciplinaire.")
    elif code == "SW10":
        n["C10"] = 2
        n["C14"] = 1
        reasons += [
            "C10=2 : un Conseil synodal comme organe consultatif et décisionnel sur des orientations de l'Église en Allemagne engage réellement la constitution pratique de l'Église.",
            "C14=1 : synodalité institutionnelle contemporaine présentée comme réforme nécessaire.",
        ]
    elif code == "SW11":
        n["C10"] = 1
        n["C14"] = 1
        reasons += [
            "C10=1 : ouverture demandée d'une discipline liée au sacerdoce ; principalement disciplinaire, mais argumentée comme réforme structurelle.",
            "C14=1 : conditions actuelles du ministère utilisées comme norme de changement.",
        ]
    elif code == "SW12":
        n["C9"] = 1
        n["C10"] = 1
        n["C14"] = 1
        reasons += [
            "C9=1 : extension de rôles liturgiques et sacramentels des non-ordonnés ; le texte préserve des distinctions mais les rend poreuses.",
            "C10=1 : tension sur le rapport ordination/mission/office.",
            "C14=1 : nouveaux services et défis contemporains structurent la demande.",
        ]
    elif code == "SW13":
        n["C4"] = 1
        n["C9"] = 1
        n["C14"] = 1
        reasons += [
            "C4=1 : bénédictions pour couples non conformes à la doctrine morale reçue ; ambiguïté sur la norme morale sous-jacente.",
            "C9=1 : proximité rituelle avec la bénédiction d'un couple, distinguée du mariage mais susceptible d'ambiguïté sacramentelle.",
            "C14=1 : changement pastoral demandé au nom de situations relationnelles contemporaines.",
        ]
    elif code == "SW14":
        n["C14"] = 0
        reasons.append("Aucune thèse moderniste : texte surtout disciplinaire et prudentiel sur prévention/intervention.")
    elif code == "SW15":
        n["C2"] = 1
        n["C4"] = 1
        n["C14"] = 1
        reasons += [
            "C2=1 : identité vécue et expérience de genre reçoivent une fonction normative forte.",
            "C4=1 : pression réelle sur l'anthropologie morale reçue, sans thèse dogmatique explicite.",
            "C14=1 : catégories contemporaines de genre orientent la reformulation pastorale.",
        ]
    elif code == "SW16":
        n["C4"] = 1
        n["C10"] = 1
        n["C11"] = 1
        n["C14"] = 1
        reasons += [
            "C4=1 : demande de discussion mondiale sur l'accès des femmes aux ministères sacramentels.",
            "C10=1 : tension sur la structure sacramentelle et hiérarchique du ministère.",
            "C11=1 : tension avec l'enseignement romain, même si elle est formulée comme requête pour le dialogue.",
            "C14=1 : égalité contemporaine et crédibilité pastorale comme moteurs de la demande.",
        ]

    # Borne: at least the plancher; add plausible severe raises.
    for c in b:
        b[c] = max(b[c], n[c])
    if code in {"SW2", "SW5", "SW8", "SW10", "SW13", "SW15", "SW16"}:
        b["C3"] = max(b["C3"], 1)
    if code in {"SW5", "SW8", "SW10", "SW12", "SW13", "SW16"}:
        b["C11"] = max(b["C11"], 1)
    if code == "SW8":
        b["C4"] = max(b["C4"], 2)
    if code == "SW10":
        b["C10"] = max(b["C10"], 2)

    points = lambda d: sum(d[c] * coef for c, _, coef in CRITERIA)
    return n, b, points(n), points(b), reasons


def best_excerpt(text, code):
    keys = {
        "SW8": ["Neubewertung", "Homosexualität", "Lehramt"],
        "SW10": ["Synodaler Rat", "Beschlussorgan"],
        "SW13": ["Segensfeiern", "Paare"],
        "SW15": ["geschlechtliche Identität", "sexuelle Orientierung"],
        "SW16": ["sakramentalen Ämtern", "Frauen"],
        "SW5": ["Frauen", "Ämtern"],
    }.get(code, ["Synodale", "Erneuerung", "Kirche", "Evangelium"])
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if len(p.strip()) > 180]
    for k in keys:
        for p in paras:
            if k.lower() in p.lower():
                return p[:3500]
    return (paras[0] if paras else text[:2500])[:3500]


def write_fiche(i, code, title, url, n, b, p, bp, reasons, text):
    rows = []
    for c, label, coef in CRITERIA:
        rows.append(f"| {c} | {label} | {n[c]} | {b[c]} | {coef} | {n[c] * coef} | {b[c] * coef} |")
    sl = slug(f"{code}-{title}")
    (ROOT / "extraits" / f"extraits-{sl}.md").write_text(
        f"# Extraits - {code} {title}\n\nSource : {url}\n\n## Passage de contrôle\n\n{best_excerpt(text, code)}\n",
        encoding="utf-8",
    )
    content = f"""# Fiche {i:02d} - {code} - {title}

- Auteur institutionnel : Synodaler Weg / Église catholique en Allemagne (DBK et ZdK)
- Genre : texte officiel voté / Beschluss
- Langue analysée : allemand
- Source officielle : {url}
- Texte intégral : [texte-integral-{sl}.txt](textes-sources/texte-integral-{sl}.txt)
- Extraits : [extraits-{sl}.md](extraits/extraits-{sl}.md)

## Verdict synthétique

- Score plancher : **{p}/90**
- Borne sévère : **{bp}/90**
- Drapeaux rouges : aucun sauf mention expresse ci-dessous

## Grille

| Critère | Objet | Plancher | Borne | Coef. | Points plancher | Points borne |
|---|---|---:|---:|---:|---:|---:|
{chr(10).join(rows)}

## Décision

{chr(10).join('- ' + r for r in reasons)}

## Réserves

La matrice mesure le modernisme au sens 1864-1950. Plusieurs difficultés de ces textes relèvent aussi de morale, discipline, ecclésiologie postérieure, droit canonique ou rapports avec le magistère récent ; ces points sont signalés seulement lorsqu'ils engagent directement un des 14 critères.
"""
    (ROOT / f"fiche-{i:02d}-{sl}.md").write_text(content, encoding="utf-8")
    return sl


def main():
    for d in ["pdf", "textes-sources", "extraits"]:
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    totals = []
    manifest = []
    for i, (code, title, url) in enumerate(DOCS, 1):
        sl = slug(f"{code}-{title}")
        pdf = ROOT / "pdf" / f"{sl}.pdf"
        txt = ROOT / "textes-sources" / f"texte-integral-{sl}.txt"
        fetch(url, pdf)
        pdf_to_text(pdf, txt)
        text = norm(txt.read_text(encoding="utf-8", errors="ignore"))
        txt.write_text(text, encoding="utf-8")
        n, b, p, bp, reasons = score_doc(code, text)
        write_fiche(i, code, title, url, n, b, p, bp, reasons, text)
        totals.append((code, title, url, p, bp, n, b))
        manifest.append({"code": code, "title": title, "url": url, "plancher": p, "borne": bp})

    total_p = sum(t[3] for t in totals)
    total_b = sum(t[4] for t in totals)
    rows = []
    for i, (code, title, _url, p, bp, _n, _b) in enumerate(totals, 1):
        sl = slug(f"{code}-{title}")
        rows.append(f"| {i:02d} | {code} | {title} | [fiche](fiche-{i:02d}-{sl}.md) | {p}/90 | {bp}/90 |")
    synthesis = f"""# Synthèse - Église catholique en Allemagne / Synodaler Weg

## Corpus

Corpus retenu : les **15 Beschlüsse** officiellement listés sur `synodalerweg.de/beschluesse`, publiés par le Synodaler Weg de l'Église catholique en Allemagne (DBK et ZdK), hors textes non adoptés et hors documents de travail.

Source-index : https://www.synodalerweg.de/beschluesse

## Résultat global

- Corpus chiffré : **{len(totals)} textes officiels votés**.
- Score plancher cumulé : **{total_p}/{len(totals) * 90}**.
- Borne sévère cumulée : **{total_b}/{len(totals) * 90}**.
- Classification plancher : **tendances modernistes** si l'on agrège le corpus ; plusieurs textes restent seulement en tensions limitées, mais le corpus n'est pas neutre.

## Tableau

| N | Code | Texte | Fiche | Plancher | Borne |
|---:|---|---|---|---:|---:|
{chr(10).join(rows)}

## Lecture d'ensemble

Les charges se concentrent sur C4, C10, C11 et C14 : relecture doctrinale ou morale au nom des situations contemporaines, transformation de structures ecclésiales, demandes de réévaluation magistérielle, et adaptation érigée en principe méthodique.

Les décharges principales sont que plusieurs textes procèdent par requête, vote consultatif ou proposition à transmettre au Saint-Siège, et non par rupture formelle d'obéissance ; plusieurs matières sont disciplinaires ou pastorales et ne suffisent pas, seules, à établir une thèse moderniste.
"""
    (ROOT / "99-SYNTHESE-EGLISE-ALLEMAGNE-SYNODALER-WEG.md").write_text(synthesis, encoding="utf-8")
    (ROOT / "00-METHODOLOGIE.md").write_text(
        "# Méthodologie\n\nCorpus officiel voté du Synodaler Weg, récupéré depuis https://www.synodalerweg.de/beschluesse. Cotation selon la matrice moderniste du dossier, avec score plancher charitable et borne sévère.\n",
        encoding="utf-8",
    )
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(totals)} documents, plancher {total_p}, borne {total_b}")


if __name__ == "__main__":
    main()
