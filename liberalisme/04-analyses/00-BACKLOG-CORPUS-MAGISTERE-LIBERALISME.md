# Backlog - extension du corpus magistere liberalisme

Date : 2026-07-08.

Ce fichier complete `00-AVANCEMENT-FICHES-INDIVIDUELLES.md`. Le suivi initial de 63 fiches est termine, mais l'audit du depot a identifie d'autres corpus locaux qui peuvent relever du magistere ou de corpus ecclesiaux ponctuels. L'objectif global ne doit donc pas etre marque comme acheve tant que ces lots n'ont pas ete arbitres et, pour les lots retenus, cotes.

## 1. Perimetre initial termine

| Lot | Source | Textes | Fiches liberalisme | Statut |
|---|---|---:|---:|---|
| Magistere modernisme de base | `modernisme/01-magistere/` | 5 | 5 | Termine |
| Vatican II | `modernisme/04-analyses/vatican2/` | 16 | 16 | Termine |
| Post-Vatican II general | `modernisme/04-analyses/magistere-post-vatican2/` | 9 | 9 | Termine |
| Jean-Paul II | `modernisme/04-analyses/ponctuelles/jean-paul-ii/` | 14 | 14 | Termine |
| Pie X | `modernisme/04-analyses/ponctuelles/pie-x/` | 19 | 19 | Termine |

Total initial : **63/63 fiches individuelles**.

## 2. Lots strictement magisteriels locaux a ajouter

| Priorite | Lot | Source locale | Textes reperes | Statut liberalisme | Remarque |
|---:|---|---|---:|---|---|
| 1 | Pie IX | `modernisme/04-analyses/ponctuelles/pie-ix/manifest.json` | 77 | Termine : 77/77 | Inclut *Quanta cura*, Vatican I, actes anti-liberaux, documents italiens/latins. Sous-lots produits : fiches 01-77. |
| 2 | Pie XI | `modernisme/04-analyses/ponctuelles/pie-xi/manifest.json` | 31 | Termine : 31/31 | Inclut *Quas primas*, *Mortalium animos*, *Divini illius magistri*, *Casti connubii*, *Divini redemptoris*. Sous-lot produit : fiches 01-31. |
| 3 | Vatican I | `modernisme/04-analyses/vatican1/` | 2 constitutions promulguees | Termine : 2/2 | *Dei Filius* et *Pastor aeternus* sont aussi presents dans le lot Pie IX ; fiches dediees creees dans `vatican1/`. |
| 4 | Concile de Trente | `modernisme/04-analyses/trente/` | 25 sessions | Termine : 25/25 | `ct00` est un index/source, non une session conciliaire ; sous-lots produits : sessions I-XXV. |

## 3. Corpus ecclesiaux ou pontificaux ponctuels a arbitrer

Ces dossiers existent localement mais ne doivent pas etre melanges automatiquement au magistere strict sans decision de perimetre.

| Lot | Source locale | Textes reperes | Statut propose |
|---|---|---:|---|
| Homelies Benoit XVI | `modernisme/04-analyses/ponctuelles/benoit-xvi-homelies/manifest.json` | 335 | Corpus homiletique pontifical retenu en fiches individuelles dans le cadre de l'objectif global : en cours, 35/335. |
| Homelies Francois | `modernisme/04-analyses/ponctuelles/francois-homelies/manifest.json` | 578 | Corpus homiletique pontifical, priorite basse ou analyse corpus. |
| Homelies Leon XIV | `modernisme/04-analyses/ponctuelles/leon-xiv-homelies/manifest.json` | 95 | Termine : 95/95 fiches individuelles. |
| Catecheses Leon XIV sur Vatican II | `modernisme/04-analyses/ponctuelles/leon-xiv-catecheses-vatican2/manifest.json` | 19 | Termine : 19/19 fiches individuelles. |
| CEF France | `modernisme/04-analyses/ponctuelles/eglise-france-cef/manifest.json` | 304 | Corpus episcopal national, non pontifical ; a traiter separement. |
| Synodaler Weg Allemagne | `modernisme/04-analyses/ponctuelles/eglise-allemagne-synodaler-weg/manifest.json` | 15 | Corpus ecclesial national, doctrinalement sensible mais non magistere pontifical. |

## 4. Regle de progression

1. Traiter d'abord les lots strictement magisteriels : Pie IX, Pie XI, Vatican I, Trente.
2. Pour Pie IX et Pie XI, produire des fiches individuelles dans `liberalisme/04-analyses/pie-ix/` et `liberalisme/04-analyses/pie-xi/`.
3. Pour les conciles pre-Vatican II, decider si la fiche doit etre par document conciliaire, par session, ou par corpus avant de produire en masse.
4. Pour les homelies et catecheses, preferer d'abord une fiche corpus et un echantillonnage raisonne, sauf instruction explicite demandant une fiche par homelie. Les homelies Leon XIV ont ete retenues en fiches individuelles dans le cadre de l'objectif global : sous-lot termine, 95/95 produit. Les homelies Benoit XVI sont maintenant retenues selon la meme logique : sous-lot en cours, 35/335 produit.
