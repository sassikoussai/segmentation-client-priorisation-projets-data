# Phase 1 — Compréhension du métier (CRISP-DM)

**Projet :** Segmentation client et priorisation d’un portefeuille de projets Data  
**Équipe :** Sassi Koussay, Med Aziz Manai  
**Données :** Online Retail II (UCI, retailer britannique, cadeaux / articles divers, 2009–2011)

---

## 1. Contexte et finalité

La direction Marketing d’un **distributeur en ligne** (anonymisé ici : « RetailCo ») dispose d’un **historique de transactions** mais n’a pas encore structuré sa base en **segments actionnables**. La segmentation doit servir à :

- **Personnaliser** les campagnes (e-mail, push, remises ciblées) ;
- **Identifier** les clients à forte valeur et ceux en **déprise** (risque de perte d’activité) ;
- **Prioriser** des futurs cas d’usage Data (churn, recommandation, scoring) à partir des segments.

**Critère de succès (phase projet) :** livrer une segmentation RFM + clustering **compréhensible par le Marketing**, documentée, avec une **roadmap** de cas d’usage priorisés (phases ultérieures).

---

## 2. Parties prenantes (fictives)

| Rôle | Besoin principal |
|------|------------------|
| **CMO** | Vision synthétique des segments, impact CA, priorités campagnes |
| **Responsable CRM / Marketing automation** | Listes clients par segment, fréquence de mise à jour |
| **Direction Data / IT** | Faisabilité technique, qualité des données, intégration outils |
| **Finance** | Cohérence des montants (devise, annulations) pour pilotage |

---

## 3. Contraintes

- **Données réelles** mais **sans données comportementales web** (uniquement transactions) : la segmentation repose sur **RFM** et comportement d’achat indirect.
- **Délai académique** : livrables sur 7 semaines (CRISP-DM + soutenance).
- **Équipe réduite** (2 personnes) : rôles partagés (analyse, BI, gestion de backlog, rédaction).
- **RGPD (fictif)** : les `CustomerID` sont des identifiants internes ; pas de données nominatives dans le jeu UCI.

---

## 4. Cadrage — objectifs de la segmentation

1. Regrouper les clients en **profils homogènes** (valeur, récence, fréquence).  
2. Permettre au Marketing de **cibler** des actions différentes par segment.  
3. Alimenter une **matrice valeur / faisabilité** pour des projets Data futurs (phase 5 du brief).

---

## 5. Cinq questions métier auxquelles la segmentation doit répondre

1. **Qui sont nos clients les plus précieux** (contribution au CA et achats récents) ?  
2. **Quels clients n’ont pas acheté depuis longtemps** mais avaient un historique significatif (risque de perte) ?  
3. **Quels clients achètent souvent mais avec un panier modeste** (potentiel de montée en gamme) ?  
4. **Quelle est la répartition géographique** des segments clés (UK vs export) pour adapter les campagnes ?  
5. **Quels segments justifient en priorité** un cas d’usage Data (ex. churn, recommandation) du point de vue **valeur / effort** ?

---

## 6. Backlog type Jira (MoSCoW) — 14 user stories

*À recopier ou importer dans Jira sous un projet « Segmentation RetailCo ».*

### Must have

1. **US-M1** — En tant que *CMO*, je veux une **vue agrégée** du nombre de clients et du CA par segment afin de valider la répartition globale.  
2. **US-M2** — En tant que *Data Analyst*, je veux un **calcul RFM** reproductible (date de référence documentée) pour assurer la comparabilité dans le temps.  
3. **US-M3** — En tant que *CRM*, je veux une **liste client → segment** exportable (CSV) pour alimenter les campagnes.  
4. **US-M4** — En tant que *équipe projet*, je veux un **rapport d’exploration** (qualité, annulations, IDs manquants) pour expliquer les limites du modèle.

### Should have

5. **US-S1** — En tant que *CMO*, je veux une **carte ou vue pays** des segments pour adapter les messages au marché.  
6. **US-S2** — En tant que *Data Scientist*, je veux un **clustering K-means** avec justification du nombre de clusters (coude + silhouette).  
7. **US-S3** — En tant que *Marketing*, je veux des **noms métier** par segment (ex. Champions, à risque) basés sur les profils RFM moyens.  
8. **US-S4** — En tant que *équipe*, je veux identifier les **comportements de volume atypique** (proxy B2B / gros comptes) pour option d’exclusion ou traitement séparé.

### Could have

9. **US-C1** — En tant que *BI*, je veux un **tableau de bord Power BI** (radar RFM, tendances) pour la communication interne.  
10. **US-C2** — En tant que *Data Scientist*, je veux des **graphiques interactifs** (Plotly) pour explorer les clusters en réunion.

### Won’t have (périmètre exclu de cette itération)

11. **US-W1** — Modèle de **churn prédictif** en production (prévu comme cas d’usage post-segmentation).  
12. **US-W2** — **Données web / navigation** pour enrichir les segments (non disponibles).  
13. **US-W3** — **Scoring temps réel** à chaque panier (hors périmètre PoC).  
14. **US-W4** — **A/B test** campagne réelle (pas de déploiement opérationnel dans le cadre académique).

---

## 7. Prochaine phase (rappel)

La **phase 2** valide la compréhension des données (volumes, qualité, saisonnalité, pays, revenus par client). Les hypothèses métier ci-dessus seront confrontées aux statistiques descriptives et aux visualisations produites dans `outputs/`.
