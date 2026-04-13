# Phase 3 — Préparation des données (CRISP-DM)

**Projet :** Segmentation client et priorisation d’un portefeuille de projets Data  
**Équipe :** Sassi Koussay, Med Aziz Manai  
**Source :** `data/online_retail_II.xlsx`  
**Date de référence RFM :** `2011-12-31`

---

## 1) Objectif de la phase

Transformer les transactions brutes en une table client robuste pour la segmentation :
- supprimer les lignes non exploitables,
- construire les variables RFM par client,
- réduire l’asymétrie des distributions,
- normaliser les features pour K-means.

---

## 2) Règles de nettoyage appliquées

À partir de `1 067 371` lignes brutes :
- exclusion des annulations (`InvoiceNo` commençant par `C`) ;
- suppression des lignes sans `CustomerID` ;
- conservation de `Quantity > 0` et `UnitPrice >= 0` ;
- calcul de `LineTotal = Quantity * UnitPrice`.

Résultat après préparation transactionnelle : `805 620` lignes valides.

---

## 3) Construction des métriques RFM

Agrégation au niveau `CustomerID` :
- **Recency_days** = jours depuis le dernier achat (référence : `2011-12-31`) ;
- **Frequency** = nombre de factures distinctes ;
- **Monetary** = somme des montants (`LineTotal`).

Table finale RFM : `5 881` clients.

---

## 4) Transformations pour le clustering

Pour limiter l’effet de longue traîne et rendre les variables comparables :
- `log_F = log1p(Frequency)` ;
- `log_M = log1p(Monetary)` ;
- standardisation (`StandardScaler`) sur les features :
  - `Recency_days`,
  - `log_F`,
  - `log_M`.

---

## 5) Contrôles de cohérence (préparation)

Fichier : `outputs/phase3_preparation_checks.json`

- `Recency_days` : min `21`, max `759`
- `Frequency` : min `1`, max `398`
- `Monetary` : min `0`, max `608821.65`
- quantile 95% `log_F` : `3.091`
- quantile 95% `log_M` : `9.162`

Interprétation :
- amplitude élevée de `Monetary` et `Frequency`, donc transformation log justifiée ;
- valeurs extrêmes présentes mais gérées par `log1p` + standardisation ;
- données prêtes pour un K-means stable.

---

## 6) Fichiers produits utiles (phase 3)

- `outputs/clients_rfm_clusters.csv` (table client complète, incluant RFM + logs + cluster)
- `outputs/phase3_preparation_checks.json` (plages et contrôles)
- `outputs/figures/scatter_recence_monetary.png` (vue de structure client)

---

## 7) Conclusion phase 3

La préparation respecte le brief :
- filtrage des annulations et IDs manquants,
- calcul RFM conforme,
- transformation des variables asymétriques,
- normalisation avant clustering.

Le dataset est prêt pour la **phase 4 — Modélisation K-means**.
