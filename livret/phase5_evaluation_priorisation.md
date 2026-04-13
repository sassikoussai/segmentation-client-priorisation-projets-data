# Phase 5 — Évaluation et priorisation (CRISP-DM)

**Projet :** Segmentation client et priorisation d’un portefeuille de projets Data  
**Équipe :** Sassi Koussay, Med Aziz Manai  
**Entrées :** résultats segmentation (`outputs/clients_rfm_clusters.csv`, `outputs/phase4_segments_kpi.csv`, `outputs/resume_modele.json`)

---

## 1) Évaluation de la cohérence métier des segments

### 1.1 Concentration de la valeur (Pareto)

D’après `outputs/resume_modele.json`, les **20 % de clients les plus contributeurs en CA** concentrent environ **77,3 %** du chiffre d’affaires total.  
Cela confirme une **forte inégalité de la valeur client**, typique du retail B2C/B2B mix, et valide l’intérêt d’une **segmentation orientée valeur**.

### 1.2 Segment « Champions » vs règle empirique 80/20

Le segment **Champions** représente :

- **28,4 %** des clients (`1668` sur `5881`) ;
- **81,9 %** du CA agrégé (fichier `outputs/phase4_segments_kpi.csv`).

Ce n’est pas exactement la règle « 20 % des clients = 80 % du CA », mais c’est **encore plus concentré** sur un socle de clients à très fort potentiel : le segment **Champions** capte à lui seul la majorité du CA. La lecture marketing reste : **priorité absolue** sur ce socle pour la rétention et la montée en panier.

### 1.3 Lisibilité des autres segments

- **Clients actifs** : volume important de clients (`35,5 %`) avec une part de CA modérée (`9,3 %`) — levier de **croissance** (fréquence, panier) plutôt que de « sauvetage » immédiat.
- **Fidèles haute valeur** : récence moyenne élevée (`~402` jours) avec encore un panier significatif — **cible prioritaire de réactivation** avant perte définitive.
- **Nouveaux / potentiel** : faible fréquence et faible CA relatif — enjeu de **conversion** (2ᵉ achat) et d’**onboarding**.

### 1.4 Limites à garder en tête

- Pas de **variable cible churn** explicite dans les données transactionnelles : les futurs modèles « churn » seront des **scores de risque** (baisse d’activité / inactivité), pas un churn certifié.
- Les **gros volumes** (proxy B2B) identifiés en phase 2 peuvent influencer les moyennes ; une option est de **traiter ces comptes à part** dans une version industrielle.
- La segmentation est **figée à une date de référence** (`2011-12-31`) : en production, il faudra un **calendrier de recalcul** (mensuel ou hebdomadaire).

---

## 2) Cas d’usage Data Science par segment (2 par segment)

Les huit cas d’usage sont détaillés et notés dans :

- `outputs/matrice_priorisation_projets.csv`

**Méthode de notation (échelle 1–5) :**

- **Valeur métier** : impact potentiel sur CA, marge, rétention, ou croissance de la base active.  
- **Faisabilité technique** : qualité des données disponibles, complexité modèle, délai de mise en œuvre, intégration CRM/Email.

**Score composite** (pour trier les priorités) : `valeur_metier × faisabilite_technique` (max 25).

Résumé par segment :

| Segment | Cas d’usage 1 | Cas d’usage 2 |
|--------|----------------|----------------|
| Champions | Scoring risque baisse d’activité / churn light | Recommandation produits (cross-sell) |
| Clients actifs | Prédiction « bon moment » d’achat | Suivi dynamique des passages de segment (CRM) |
| Fidèles haute valeur | Réactivation + probabilité de réponse | Détection baisse de panier moyen |
| Nouveaux / potentiel | Onboarding 2ᵉ achat (propension) | Détection « un seul achat » à risque |

---

## 3) Matrice valeur / faisabilité (synthèse)

Les scores complets figurent dans `outputs/matrice_priorisation_projets.csv`.  
Vue synthétique des couples **(V, F)** les plus intéressants :

| ID | Intitulé (court) | V | F | V×F |
|----|-------------------|---|---|-----|
| CU-01 | Scoring risque Champions | 5 | 4 | **20** |
| CU-05 | Réactivation Fidèles haute valeur | 5 | 4 | **20** |
| CU-07 | Onboarding 2ᵉ achat | 4 | 5 | **20** |
| CU-03 | Bon moment d’achat (Clients actifs) | 4 | 4 | 16 |
| CU-04 | Passages de segment (CRM) | 3 | 5 | 15 |
| CU-06 | Baisse panier moyen (Fidèles) | 4 | 4 | 16 |
| CU-08 | Un seul achat à risque | 3 | 5 | 15 |
| CU-02 | Recommandation Champions | 4 | 3 | 12 |

---

## 4) Les trois projets Data prioritaires

Fichier dédié : `outputs/top3_projets_prioritaires.csv`

1. **CU-01 — Scoring risque de baisse d’activité (Champions)**  
   Protège la majorité du CA ; données déjà riches côté transactions.

2. **CU-05 — Réactivation ciblée + probabilité de réponse (Fidèles haute valeur)**  
   Segment à récence élevée : chaque point de CA récupéré a un **effet direct** sur la rentabilité.

3. **CU-07 — Onboarding 2ᵉ achat avec scoring de propension (Nouveaux / potentiel)**  
   **Faisabilité élevée** et effet **structurant** sur la taille future des segments « actifs » et « Champions ».

> Remarque : CU-01, CU-05 et CU-07 ont le **même score composite (20)**. Le classement final tient compte de l’**enjeu CA immédiat** (CU-01), du **levier réactivation** (CU-05), puis de la **construction de la base** (CU-07).

---

## 5) Épiques Jira suggérées (portefeuille — brouillon)

À créer dans Jira sous forme d’**Epics** (1 Epic = 1 cas d’usage prioritaire) :

| Epic | Titre | Critères d’acceptation (exemples) |
|------|--------|-----------------------------------|
| EPIC-CU-01 | Scoring risque Champions | Score par client ; seuil d’alerte ; export CSV ; note méthodo |
| EPIC-CU-05 | Réactivation Fidèles HV | Modèle ou score ; liste campagne ; KPI taux de réachat |
| EPIC-CU-07 | Onboarding 2ᵉ achat | Scoring ; parcours 3 emails ; suivi taux de 2ᵉ achat à 30 j |

---

## 6) Transition vers la phase 6 (déploiement / restitution)

Les livrables attendus en phase 6 complètent la chaîne :

- **Power BI** : radar RFM, carte pays, évolution valeur par segment (données déjà exportées : `outputs/pays_cluster_clients.csv`, `outputs/ca_mensuel_par_cluster.csv`, `outputs/clients_rfm_clusters.csv`).
- **Jira** : Epics + roadmap 3 mois pour CU-01, CU-05, CU-07.
- **Note CMO** (2 pages) : synthèse exécutive à partir de ce document.

---

## 7) Fichiers produits (phase 5)

| Fichier | Rôle |
|---------|------|
| `outputs/matrice_priorisation_projets.csv` | Matrice complète (8 cas d’usage) |
| `outputs/top3_projets_prioritaires.csv` | Top 3 avec justification courte |
| `livret/phase5_evaluation_priorisation.md` | Ce document (intégrable au rapport CRISP-DM) |
