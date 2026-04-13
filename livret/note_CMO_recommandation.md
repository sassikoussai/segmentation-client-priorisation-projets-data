# Note de recommandation à l’attention du Chief Marketing Officer (CMO) — RetailCo (fictif)

**Objet :** Segmentation client RFM + clustering et priorisation des projets Data  
**Auteurs :** Sassi Koussay, Med Aziz Manai — équipe projet Data  
**Date de référence analyse :** 31 décembre 2011 (alignement pédagogique avec le jeu UCI *Online Retail II*)  
**Périmètre :** base clients nettoyée (**5 881** clients distincts après exclusion des annulations et des lignes sans identifiant client)

---

## 1. Synthèse exécutive

La base a été segmentée en **quatre profils** à l’aide des dimensions **Récence**, **Fréquence** et **Montant** (RFM), complétées par un **clustering K-means** pour homogénéiser les groupes statistiques. Le résultat est **actionnable** pour le pilotage marketing : un petit nombre de segments concentre l’essentiel de la valeur.

**Constat majeur :** le segment **« Champions »** représente environ **28 %** des clients mais environ **82 %** du chiffre d’affaires analysé. La règle empirique de Pareto est largement respectée : les **20 %** de clients les plus « monétaires » concentrent environ **77 %** du CA. La priorisation marketing doit donc distinguer clairement **rétention de la valeur** (haut de gamme) et **développement de la masse** (fréquence / second achat).

**Recommandation stratégique :** lancer en priorité trois initiatives Data, déjà classées dans la matrice valeur / faisabilité : (1) **scoring de risque** sur les Champions, (2) **réactivation** ciblée des « Fidèles haute valeur », (3) **onboarding** orienté **second achat** pour les « Nouveaux / potentiel ».

---

## 2. Lecture opérationnelle des segments

| Segment | Rôle stratégique | Action prioritaire |
|--------|-------------------|--------------------|
| **Champions** | Socle du CA | Rétention, anti-churn « light », montée en panier maîtrisée |
| **Clients actifs** | Volume et croissance | Fréquence d’achat, personnalisation raisonnable |
| **Fidèles haute valeur** | Patrimoine à risque (récence élevée) | Campagnes de réactivation avant bascule vers l’inactivité |
| **Nouveaux / potentiel** | Levier de demain | Parcours d’accueil et conversion vers un 2ᵉ achat |

Cette lecture doit être **revue trimestriellement** : une segmentation « figée » perd vite son efficacité si les comportements d’achat évoluent (saisonnalité, mix produit, inflation des coûts d’acquisition).

---

## 3. Décision demandée au Marketing (go / no-go)

Nous sollicitons votre **validation** pour :

1. **Adopter** la segmentation à quatre groupes comme **référentiel interne** pour les campagnes CRM et les briefs créatifs (noms métier validés ci-dessus).  
2. **Financer** les trois Epics Data prioritaires (voir `livret/portefeuille_jira_epics_roadmap.md` et `outputs/top3_projets_prioritaires.csv`) sur un horizon de **trois mois**, avec un objectif minimal mesurable par Epic (taux de réachat, taux de réactivation, taux de 2ᵉ achat à 30 jours).  
3. **Industrialiser** la mise à jour des scores (mensuelle recommandée) dès que l’équipe IT valide le pipeline de données.

---

## 4. Limites et prudence

Les données historiques **ne contiennent pas** d’indicateurs comportementaux web ni de consentements marketing détaillés : les modèles resteront des **scores de risque / propension** calibrés sur l’historique d’achat. Toute mise en production devra respecter la **politique données personnelles** et la **documentation** des traitements (registre RGPD, droits des personnes), même dans un cadre académique simulé.

---

**Contact projet :** équipe Segmentation — RetailCo (fictif)  
**Annexes techniques :** `livret/phase5_evaluation_priorisation.md`, `outputs/clients_rfm_clusters.csv`, `livret/guide_power_bi_segmentation.md`.
