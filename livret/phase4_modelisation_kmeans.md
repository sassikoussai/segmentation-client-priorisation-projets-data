# Phase 4 — Modélisation (K-means) (CRISP-DM)

**Projet :** Segmentation client et priorisation d’un portefeuille de projets Data  
**Équipe :** Sassi Koussay, Med Aziz Manai  
**Entrée modèle :** table RFM préparée (`Recency_days`, `log_F`, `log_M`)

---

## 1) Méthode utilisée

Algorithme : `KMeans` (scikit-learn), avec :
- plage testée `k = 2 ... 10`,
- `random_state = 42`,
- `n_init = "auto"`.

Critères analysés :
- **Inertie** (méthode du coude),
- **Silhouette score**.

Brief académique : privilégier une segmentation interprétable de **4 à 6 segments**.

---

## 2) Sélection du nombre de clusters

Résultats principaux (fichier `outputs/resume_modele.json`) :
- silhouette max globale à `k=2` (`0.418`) ;
- dans l’intervalle métier recommandé (`4..6`), meilleur score à :
  - `k=4` avec silhouette `0.384`.

Décision retenue : **`k = 4`**  
Raison : compromis entre qualité statistique et exploitabilité marketing.

Graphiques associés :
- `outputs/figures/coude_inertie.png`
- `outputs/figures/silhouette_par_k.png`

---

## 3) Profils des segments (k=4)

Source : `outputs/phase4_segments_kpi.csv`

1. **Champions**  
   - `28.36%` des clients (`1668`)  
   - `81.94%` du CA  
   - Récence faible (`~69 jours`), fréquence élevée (`~15.95`), montant élevé.

2. **Clients actifs**  
   - `35.54%` des clients (`2090`)  
   - `9.30%` du CA  
   - récence relativement récente (`~94 jours`), fréquence modérée (`~2.76`).

3. **Fidèles haute valeur**  
   - `15.24%` des clients (`896`)  
   - `7.02%` du CA  
   - fréquence moyenne (`~3.50`), montant correct, mais récence plus ancienne (`~402 jours`).

4. **Nouveaux / potentiel**  
   - `20.86%` des clients (`1227`)  
   - `1.74%` du CA  
   - faible fréquence (`~1.20`) et montant faible.

---

## 4) Validation métier initiale

- Concentration de valeur forte : les `20%` top clients génèrent `~77.26%` du CA (`outputs/resume_modele.json`), cohérent avec une logique Pareto.
- Segments suffisamment différenciés pour piloter des actions distinctes (fidélisation VIP, réactivation, onboarding).
- Segmentation exploitable pour phase 5 (priorisation cas d’usage).

---

## 5) Limites de la modélisation actuelle

- K-means suppose des clusters convexes et sensibles aux points extrêmes.
- Les labels métiers sont dérivés des moyennes RFM (règles expertes), pas supervisés.
- Pas d’enrichissement comportemental (web / produits) à ce stade.

---

## 6) Sorties phase 4

- `outputs/profils_clusters.csv` (moyennes RFM par cluster)
- `outputs/phase4_segments_kpi.csv` (poids client et CA par segment)
- `outputs/clients_rfm_clusters.csv` (assignation client → cluster)
- `outputs/figures/coude_inertie.png`
- `outputs/figures/silhouette_par_k.png`
- `outputs/figures/scatter_recence_monetary.png`

---

## 7) Conclusion phase 4

La modélisation produit **4 segments actionnables** et cohérents métier, avec une forte capacité à isoler un segment de haute valeur (`Champions`).  
Cette base est prête pour la **phase 5** : évaluation métier approfondie et matrice de priorisation des cas d’usage Data.
