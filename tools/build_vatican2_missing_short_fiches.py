#!/usr/bin/env python3
from pathlib import Path

# NOTE MIGRATION 2026-07-10 : le corpus source Vatican II vit desormais sous
# sources/magistere/vatican2/ (ADR-0003). Les fichiers francais portent le suffixe _fr.
# Ce script de construction (one-shot, deja execute) a ete repointe en consequence.
ROOT = Path("modernisme/04-analyses/vatican2")
SRC = Path("sources/magistere/vatican2") / "traduction-travail-fr"
EX = ROOT / "textes-sources"

CRITERIA = [
    ("C1", "Agnosticisme / phénoménisme", 3),
    ("C2", "Immanence vitale / foi-sentiment", 3),
    ("C3", "Révélation immanente / continue", 3),
    ("C4", "Évolution des dogmes / relativisme des formules", 3),
    ("C5", "Inspiration / inerrance niées ou limitées", 2),
    ("C6", "Historicité des Évangiles dissoute", 2),
    ("C7", "Critique érigée en règle souveraine", 2),
    ("C8", "Christ de l'histoire / Christ de la foi", 3),
    ("C9", "Sacrements d'origine communautaire / symboles", 2),
    ("C10", "Église non instituée / constitution mutable", 2),
    ("C11", "Insubordination au magistère", 2),
    ("C12", "Double vérité", 1),
    ("C13", "Mépris de la scolastique et de la tradition", 1),
    ("C14", "Adaptation / nouveauté comme norme doctrinale", 1),
]

DOCS = [
    {
        "file": "02-inter-mirifica.md",
        "fiche": "fiche-08-inter-mirifica.md",
        "excerpt": "extraits-inter-mirifica.md",
        "title": "Inter Mirifica",
        "subtitle": "Décret sur les moyens de communication sociale",
        "score": {},
        "severe": {"C14": 1},
        "reasons": [
            "Le texte est essentiellement disciplinaire et pastoral : usage des moyens de communication, formation de la conscience, compétence des évêques.",
            "Décharges fortes : l'Église est dite fondée par le Christ pour apporter le salut et prêcher l'Évangile ; l'autorité ecclésiastique est constamment présupposée.",
            "Le vocabulaire du progrès et de la société moderne reste instrumental ; il n'est pas érigé en norme doctrinale.",
        ],
        "tensions": [
            "C14 en borne seulement : le texte emploie progrès, société moderne et moyens adaptés, mais dans un domaine technique et moralement encadré.",
        ],
    },
    {
        "file": "04-orientalium-ecclesiarum.md",
        "fiche": "fiche-09-orientalium-ecclesiarum.md",
        "excerpt": "extraits-orientalium-ecclesiarum.md",
        "title": "Orientalium Ecclesiarum",
        "subtitle": "Décret sur les Églises orientales catholiques",
        "score": {},
        "severe": {"C10": 1},
        "reasons": [
            "Le décret affirme une même foi, les mêmes sacrements et le même gouvernement, avec primauté romaine.",
            "La diversité des rites et disciplines orientales est traitée comme discipline légitime dans l'unité catholique, non comme constitution mutable de l'Église.",
            "La communicatio in sacris est encadrée par le refus de l'adhésion formelle à l'erreur et par le danger d'égarement.",
        ],
        "tensions": [
            "C10 en borne seulement : diversité des Églises particulières, restauration de droits patriarcaux et adaptation des disciplines peuvent être lus sévèrement comme déplacement institutionnel, mais le texte verrouille l'unité de foi, sacrements, gouvernement et primauté.",
        ],
    },
    {
        "file": "05-unitatis-redintegratio.md",
        "fiche": "fiche-10-unitatis-redintegratio.md",
        "excerpt": "extraits-unitatis-redintegratio.md",
        "title": "Unitatis Redintegratio",
        "subtitle": "Décret sur l'œcuménisme",
        "score": {"C10": 1, "C14": 1},
        "severe": {"C3": 1, "C10": 1, "C14": 1},
        "reasons": [
            "C10=1 : le texte parle de communautés séparées comme Églises ou communautés et reconnaît hors des limites visibles catholiques plusieurs éléments et actions de salut ; le sens catholique reste disponible parce que tout est rapporté à l'unique Église du Christ confiée à l'Église catholique.",
            "C14=1 : lexique nouveau d'œcuménisme, dialogue et frères séparés, avec posture positive inédite.",
            "Décharges : une seule Église fondée par le Christ, primauté de Pierre, sacrements et gouvernement apostolique sont explicitement affirmés ; les éléments hors de la structure catholique sont dits appartenir de droit à l'unique Église du Christ.",
        ],
        "tensions": [
            "C3 en borne : la reconnaissance des signes des temps et des actions salutaires hors des frontières visibles peut être lue sévèrement comme valorisation théologique de l'histoire ecclésiale séparée ; le texte ne fait toutefois pas de ces communautés des sources de révélation.",
        ],
    },
    {
        "file": "06-christus-dominus.md",
        "fiche": "fiche-11-christus-dominus.md",
        "excerpt": "extraits-christus-dominus.md",
        "title": "Christus Dominus",
        "subtitle": "Décret sur la charge pastorale des évêques",
        "score": {},
        "severe": {"C10": 1},
        "reasons": [
            "Le décret est institutionnel et disciplinaire : évêques, synode, curie, diocèses, conférences épiscopales.",
            "Décharges : primauté ordinaire, suprême, plénière et immédiate du Pontife romain ; les évêques agissent en communion hiérarchique et sous son autorité.",
            "Aucune thèse moderniste n'est nécessaire au propos.",
        ],
        "tensions": [
            "C10 en borne seulement : synode des évêques, conférences épiscopales et réforme curiale peuvent être lus comme reconfiguration institutionnelle ; le texte les subordonne explicitement à la primauté romaine.",
        ],
    },
    {
        "file": "07-perfectae-caritatis.md",
        "fiche": "fiche-12-perfectae-caritatis.md",
        "excerpt": "extraits-perfectae-caritatis.md",
        "title": "Perfectae Caritatis",
        "subtitle": "Décret sur la rénovation et l'adaptation de la vie religieuse",
        "score": {},
        "severe": {"C14": 1},
        "reasons": [
            "Le texte porte sur la rénovation disciplinaire et spirituelle des instituts religieux.",
            "Décharges : la norme ultime est de suivre le Christ selon l'Évangile ; retour aux sources, traditions saines, autorité de l'Église et primat de la rénovation spirituelle sont affirmés.",
            "L'adaptation aux conditions nouvelles d'existence n'est pas une norme doctrinale.",
        ],
        "tensions": [
            "C14 en borne seulement : l'adaptation est centrale dans le vocabulaire du décret, mais elle est bornée par l'Évangile, le charisme propre, les traditions saines et l'autorité compétente.",
        ],
    },
    {
        "file": "08-optatam-totius.md",
        "fiche": "fiche-13-optatam-totius.md",
        "excerpt": "extraits-optatam-totius.md",
        "title": "Optatam Totius",
        "subtitle": "Décret sur la formation des prêtres",
        "score": {},
        "severe": {"C7": 1, "C14": 1},
        "reasons": [
            "Le décret concerne la formation sacerdotale : discipline, pédagogie, philosophie, théologie et pastorale.",
            "Décharges : formation à la Parole de Dieu, à l'Eucharistie, au sacrifice, au magistère, à saint Thomas et à l'autorité ecclésiastique.",
            "Les apports psychologiques, sociologiques et pédagogiques sont instrumentaux et encadrés par la foi et le magistère.",
        ],
        "tensions": [
            "C7/C14 en borne : méthodes modernes, sciences humaines et adaptation pastorale sont fortement présents ; le texte les subordonne toutefois à la foi, au magistère et à la théologie reçue.",
        ],
    },
    {
        "file": "12-apostolicam-actuositatem.md",
        "fiche": "fiche-14-apostolicam-actuositatem.md",
        "excerpt": "extraits-apostolicam-actuositatem.md",
        "title": "Apostolicam Actuositatem",
        "subtitle": "Décret sur l'apostolat des laïcs",
        "score": {"C14": 1},
        "severe": {"C2": 1, "C14": 1},
        "reasons": [
            "C14=1 : le texte relit fortement l'apostolat des laïcs dans le contexte du progrès scientifique, technique, social et des conditions nouvelles.",
            "Décharges : l'apostolat vient de l'union au Christ, du baptême, de la confirmation, de l'Eucharistie, et s'exerce en communion avec les pasteurs.",
            "La mission reste le salut des hommes par la foi au Christ et par sa grâce.",
        ],
        "tensions": [
            "C2 en borne : le vocabulaire de la présence au monde, de la conscience chrétienne et de l'action dans l'ordre temporel pourrait être lu comme déplacement vers l'expérience ; le texte l'ancre dans les sacrements et la grâce.",
        ],
    },
    {
        "file": "14-ad-gentes.md",
        "fiche": "fiche-15-ad-gentes.md",
        "excerpt": "extraits-ad-gentes.md",
        "title": "Ad Gentes",
        "subtitle": "Décret sur l'activité missionnaire de l'Église",
        "score": {"C3": 1, "C14": 1},
        "severe": {"C2": 1, "C3": 1, "C14": 1},
        "reasons": [
            "C3=1 : le texte parle de semences du Verbe, de richesses distribuées par Dieu aux nations et de traditions pouvant être orientation vers le vrai Dieu ou préparation à l'Évangile ; lecture catholique possible, mais zone sensible au regard de la révélation et des religions.",
            "C14=1 : adaptation missionnaire, insertion dans les cultures et reconnaissance des biens des peuples reçoivent une fonction méthodique.",
            "Décharges : mission fondée sur le mandat exprès du Christ, nécessité de prêcher la foi et le salut, baptême, incorporation à l'Église, Église sacrement universel du salut.",
        ],
        "tensions": [
            "C2 en borne : la valorisation des cultures et traditions religieuses peut être lue sévèrement comme poids théologique de l'expérience religieuse des peuples ; le texte maintient le primat du Christ et de l'Évangile.",
        ],
    },
    {
        "file": "15-presbyterorum-ordinis.md",
        "fiche": "fiche-16-presbyterorum-ordinis.md",
        "excerpt": "extraits-presbyterorum-ordinis.md",
        "title": "Presbyterorum Ordinis",
        "subtitle": "Décret sur le ministère et la vie des prêtres",
        "score": {"C14": 1},
        "severe": {"C10": 1, "C14": 1},
        "reasons": [
            "C14=1 : le décret parle du ministère des prêtres dans la rénovation de l'Église et demande des adaptations aux conditions pastorales.",
            "Décharges : sacerdoce sacramentel, caractère spécial, agir au nom du Christ Tête, sacrifice eucharistique, pénitence, hiérarchie et évêque sont fortement affirmés.",
            "Aucune genèse communautaire du sacerdoce ou des sacrements n'est soutenue.",
        ],
        "tensions": [
            "C10 en borne : insistance sur communauté, coopération et conditions nouvelles ; le texte maintient cependant l'ordre épiscopal, la mission canonique et l'autorité du Christ.",
        ],
    },
]


def points(scores):
    return sum(scores.get(c, 0) * coef for c, _, coef in CRITERIA)


def classify(score):
    if score <= 9:
        return "Aucun indice sérieux"
    if score <= 24:
        return "Tendances modernistes"
    if score <= 44:
        return "Orientation moderniste caractérisée"
    return "Système moderniste"


def excerpt(text):
    paras = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 250]
    keys = ["Église", "Christ", "adapt", "dialogue", "sacrement", "mission", "autorité", "tradition"]
    for key in keys:
        for p in paras:
            if key.lower() in p.lower():
                return p[:3500]
    return (paras[0] if paras else text[:2500])[:3500]


def write_doc(d):
    text = (SRC / d["file"]).read_text(encoding="utf-8")
    p = points(d["score"])
    b = points(d["severe"])
    rows = []
    for c, label, coef in CRITERIA:
        n = d["score"].get(c, 0)
        s = d["severe"].get(c, n)
        rows.append(f"| {c} | {label} | {n} | {s} | {coef} | {n * coef} | {s * coef} |")
    fiche = f"""# FICHE D'ANALYSE — {d['title'].upper()}

> Fiche courte de complément du cycle Vatican II. Texte officiel récupéré depuis `vatican.va`, lu à partir du fichier intégral local `sources/magistere/vatican2/traduction-travail-fr/{d['file']}`. Méthode : matrice 1864-1950, position fictive au 8 décembre 1965, tensions signalées non tranchées.

## 1. Identification

| Champ | Valeur |
|---|---|
| Titre | *{d['title']}* — {d['subtitle']} |
| Auteur | Concile Vatican II, promulgué par Paul VI avec les Pères du Concile |
| Texte lu en intégralité ? | Oui — source locale issue de `vatican.va` |
| Niveau de fiche | Fiche courte de cycle, destinée à compléter les 16 textes pour la cotation corpus |

## 2. Grille de cotation

| Critère | Intitulé | Plancher | Borne sévère | Coef. | Points | Points sévères |
|---|---|---:|---:|---:|---:|---:|
{chr(10).join(rows)}

**Score total : {p}/90.**  
**Borne sévère : {b}/90.**  
Classification plancher : **{classify(p)}**.  
Classification sévère : **{classify(b)}**.

## 3. Drapeaux rouges

| Vérification | Résultat |
|---|---|
| Proposition de *Lamentabili* affirmée en substance | Non |
| C4 = 3 | Non |
| C1/C2 >= 2 avec C4 >= 2 | Non |

## 4. Jugement motivé

{chr(10).join('- ' + r for r in d['reasons'])}

## 5. Tensions signalées, non tranchées

{chr(10).join('- ' + t for t in d['tensions'])}

## 6. Réserves

Cette fiche complète le cycle sur un texte moins central que les constitutions et déclarations déjà traitées longuement. Elle ne remplace pas une fiche longue paragraphe par paragraphe ; elle suffit toutefois pour la cotation corpus parce qu'aucun drapeau rouge ni note 2 n'y est retenu.
"""
    (ROOT / d["fiche"]).write_text(fiche, encoding="utf-8")
    (EX / d["excerpt"]).write_text(f"# Extraits - {d['title']}\n\nSource : `sources/magistere/vatican2/traduction-travail-fr/{d['file']}`\n\n{excerpt(text)}\n", encoding="utf-8")


def main():
    for d in DOCS:
        write_doc(d)
        print(d["title"], points(d["score"]), points(d["severe"]))


if __name__ == "__main__":
    main()
