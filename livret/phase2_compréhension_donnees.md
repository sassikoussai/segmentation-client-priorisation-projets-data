# Phase 2 — Compréhension des données (CRISP-DM)

**Projet :** Segmentation client et priorisation d’un portefeuille de projets Data  
**Équipe :** Sassi Koussay, Med Aziz Manai  
**Source :** `data/online_retail_II.xlsx` (UCI Machine Learning Repository, dataset 502)  
**Période couverte :** du **2009-12-01** au **2011-12-09** (deux feuilles Excel : « Year 2009-2010 » et « Year 2010-2011 »).

---

## 1. Schéma logique des variables (après normalisation)

Les colonnes du fichier UCI II diffèrent légèrement des noms « classiques » ; le script `scripts/rfm_kmeans_pipeline.py` les renomme ainsi :

| Colonne source (xlsx) | Nom utilisé en analyse |
|------------------------|-------------------------|
| Invoice | InvoiceNo |
| Price | UnitPrice |
| Customer ID | CustomerID |
| StockCode, Description, Quantity, InvoiceDate, Country | inchangés |

**Mesures dérivées :** `LineTotal = Quantity × UnitPrice` (montant ligne, en livres sterling £).

---

## 2. Volumes et périmètre

| Indicateur | Valeur |
|------------|--------|
| Lignes de transactions (brut, concaténation des deux feuilles) | **1 067 371** |
| Lignes après nettoyage (hors annulations, avec `CustomerID`, quantités et prix valides) | **805 620** |
| Clients distincts (nettoyé) | **5 881** |
| Chiffre d’affaires total (lignes nettoyées) | **≈ 17,74 M£** |
| Nombre de pays | **41** |

Le jeu décrit un **commerce en ligne non-boutique** orienté **Royaume-Uni** ; une part importante du CA est concentrée sur le marché domestique (voir section 4).

---

## 3. Qualité des données et anomalies

| Problème | Ordre de grandeur |
|----------|-------------------|
| **`CustomerID` manquant** (lignes brutes) | **22,77 %** des lignes — non attribuables à un client ; **exclues** du calcul RFM. |
| **Annulations** (`InvoiceNo` commençant par **C**) | **19 494** lignes — exclues du périmètre « achat ». |
| **Quantités ≤ 0** (hors annulations déjà filtrées côté brut) | **22 950** lignes signalées au brut ; le filtre final impose `Quantity > 0`. |
| **Prix unitaire négatif** | **5** lignes au total (volume négligeable). |

Ces points sont **documentés** pour éviter une sur-interprétation du CA « brut » vs CA « nettoyé ». La phase **Data Preparation** (phase 3) formalise les règles de filtrage.

---

## 4. Répartition géographique (CA)

Les **trois premiers pays** par chiffre d’affaires (données nettoyées) :

1. **United Kingdom** — ≈ **14,72 M£**  
2. **EIRE** (Irlande) — ≈ **0,62 M£**  
3. **Pays-Bas** — ≈ **0,55 M£**

Le fichier détaillé `outputs/phase2/top20_pays_ca.csv` liste les 20 premiers pays (lignes, CA, nombre de clients). Pour le **tableau de bord** Power BI, une **carte** par pays et segment est pertinente ; l’axe principal reste le **UK**.

---

## 5. Distributions et « longue traîne »

- **Montants de ligne** : distribution **très asymétrique** (queues épaisses). Une visualisation en **log(1 + LineTotal)** (`outputs/figures/phase2_hist_montant_ligne_log.png`) met en évidence la longue traîne : peu de lignes très élevées, nombreuses petites lignes.  
- **Revenu par client** : statistiques dans `outputs/phase2/describe_revenu_client.csv` (distribution fortement inégale — cohérent avec une règle de **Pareto** à vérifier en phase 5).  
- **Nombre de lignes par client** : `outputs/phase2/describe_nb_lignes_par_client.csv` et histogramme tronqué au **p99** (`outputs/figures/phase2_hist_volume_par_client.png`) pour lisibilité.

---

## 6. Saisonnalité

La série **CA par mois** (`outputs/phase2/ca_par_mois.csv` et graphique `outputs/figures/phase2_ca_mensuel.png`) permet de repérer des **pics** (typiquement fin d’année / fêtes). Le Marketing pourra aligner certaines **campagnes** sur ces pics ; la segmentation RFM reste calculée à une **date de référence fixe** (2011-12-31, comme dans le brief) pour homogénéiser la **récence**.

---

## 7. Clients à volume atypique (proxy « B2B / gros comptes »)

À partir de seuils sur les **quantités** (ex. **p99.9** des quantités par ligne ≈ **576** unités) et sur les **agrégats par client** (revenu total, somme des quantités), **135 clients** sont listés dans `outputs/phase2/candidats_volume_atypique.csv` comme **candidats** à comportement grossiste ou commandes exceptionnelles.  
**Recommandation :** en phase 3–4, décider si ces clients sont **conservés**, **exclus**, ou **segmentés à part** pour ne pas **biaiser** le K-means vers quelques outliers extrêmes.

---

## 8. Corrélations (lignes propres)

Une **heatmap** des corrélations entre `Quantity`, `UnitPrice` et `LineTotal` sur un **échantillon** de lignes (`outputs/figures/phase2_correlation_heatmap.png`) illustre la relation mécanique **LineTotal** ↔ quantité et prix. Elle sert surtout à la **pédagogie** et au contrôle de cohérence (pas de « surprise » majeure attendue).

---

## 9. Synthèse JSON machine-lisible

Les indicateurs numériques consolidés sont dans `outputs/phase2/phase2_synthese.json` (pour automatiser des mises à jour du rapport ou du tableau de bord).

---

## 10. Conclusion phase 2 et passage à la phase 3

Les données sont **riches en volume** mais présentent une **part significative d’IDs clients manquants** et des **annulations** à traiter systématiquement. La **structure UK-centrée** et la **forte asymétrie** des montants imposent les transformations prévues dans le brief (**log** sur F et M, **normalisation**, éventuelle **gestion des outliers**).  

La **phase 3 — Data Preparation** appliquera précisément ces règles sur le jeu filtré, puis calculera les scores **RFM** (récence par rapport au **2011-12-31**).

---

## Annexe — Fichiers produits (phase 2)

| Fichier | Contenu |
|---------|---------|
| `outputs/phase2/phase2_synthese.json` | Indicateurs clés JSON |
| `outputs/phase2/top20_pays_ca.csv` | Top pays |
| `outputs/phase2/ca_par_mois.csv` | CA agrégé mensuel |
| `outputs/phase2/describe_revenu_client.csv` | Stats revenu par client |
| `outputs/phase2/describe_nb_lignes_par_client.csv` | Stats volume transactions |
| `outputs/phase2/candidats_volume_atypique.csv` | Liste restreinte « gros volumes » |
| `outputs/figures/phase2_*.png` | Graphiques (saisonnalité, distributions, corrélations) |
