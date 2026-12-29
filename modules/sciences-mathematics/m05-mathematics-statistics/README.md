# Chaire Mathématiques et statistiques : trois séries (v0.1)

> École des Sciences et des Mathématiques (domaine CITE-F 05, domaine détaillé 054). Décision de Nathan du 28 décembre 2026 : il tient la chaire et enseigne les trois séries ; la chaire est critique et démarre en même temps que les chaires de l'École du Numérique. **Statut : v0.1, à relire par Nathan.** Le prix de la catégorie N reste à fixer : les pages du site attendent ce prix. Aucune date de cohorte n'est fixée ici : les cohortes démarrent le premier lundi du mois.

Format commun : 5 ateliers de 4 h (deux sprints de deux semaines, puis l'atelier de démonstration), 20 h encadrées et 40 h de projet, 2 crédits. Chaque apprenant applique les mathématiques à un problème réel de son projet ; les outils (Python, carnets Kaggle, Lean) servent à calculer, vérifier et prouver, et l'IA aide à explorer, jamais à remplacer la preuve.

| Code | Module | Valeur à la fin du module | Suite |
|---|---|---|---|
| M05-001A | Mathématiques pour l'IA (Mathematics for AI) | Les calculs d'un modèle d'apprentissage refaits à la main puis en code, sur ses propres données | T06-001A |
| M05-002A | Statistiques appliquées (Applied Statistics) | Une étude statistique complète de son projet : question, données, modèle, conclusion chiffrée et limites | T06-003A |
| M05-003A | Preuves formelles avec Lean (Formal Proofs with Lean) | Des propriétés de son projet (algorithme, règle métier, calcul) énoncées et prouvées dans Lean | B06-007A |

## M05-001A — Mathématiques pour l'IA
**Pour qui :** étudiants, développeurs et analystes qui veulent comprendre ce que calcule un modèle d'IA. Niveau lycée scientifique conseillé.
1. **Cadrage et vecteurs** : le problème du projet, les données vues comme des vecteurs et des matrices ; revue : fiche projet et critères.
2. **Algèbre linéaire** : produits, projections, décompositions (valeurs propres, SVD) ; revue de fin de sprint 1 : la réduction de dimension de ses données.
3. **Calcul différentiel et optimisation** : gradients, règle de la chaîne, descente de gradient ; revue : un modèle entraîné à la main puis en code.
4. **Probabilités pour l'apprentissage** : lois, espérance, vraisemblance ; revue de fin de sprint 2 : le modèle évalué face aux critères.
5. **Communiquer** : démonstration et explication des calculs devant la cohorte.

## M05-002A — Statistiques appliquées
**Pour qui :** étudiants (mémoires compris), chercheurs, analystes et responsables qui décident avec des chiffres.
1. **Cadrage et question** : la question statistique du projet, la population, les variables ; revue : protocole et critères.
2. **Décrire et visualiser** : statistiques descriptives, graphiques honnêtes ; revue de fin de sprint 1 : l'analyse descriptive des données réelles.
3. **Inférer** : intervalles de confiance, tests, taille d'échantillon ; revue : les tests appliqués et leur interprétation.
4. **Modéliser** : régression, classification, validation ; revue de fin de sprint 2 : le modèle et ses limites.
5. **Communiquer** : le rapport statistique et sa présentation.

## M05-003A — Preuves formelles avec Lean
**Pour qui :** développeurs, étudiants en mathématiques ou en informatique, et équipes qui veulent prouver qu'un logiciel ou une règle est correct. M05-001A ou une pratique de la programmation conseillée.
1. **Cadrage et logique** : énoncer précisément ce qu'on veut prouver dans son projet ; premiers pas dans Lean ; revue : les énoncés à prouver.
2. **Preuves de base** : propositions, quantificateurs, tactiques ; revue de fin de sprint 1 : premières preuves vérifiées.
3. **Récurrence et structures** : entiers, listes, fonctions récursives et leurs propriétés ; revue : une fonction de son projet et sa preuve.
4. **Programmes prouvés** : spécifier et prouver un algorithme ou une règle métier, avec la bibliothèque Mathlib ; revue de fin de sprint 2 : propriétés prouvées face aux critères.
5. **Communiquer** : démonstration des preuves et de ce qu'elles garantissent.

Lien avec la stratégie : la sécurité prouvée mathématiquement de la plateforme AIEB et des projets de Nathan s'appuie sur cette série.

## Les éléments à réviser par Nathan
Chaque source a sa demande de lecture dans Notion ; elle ne sert qu'après lecture complète par Nathan.
1. Deisenroth, M. P., Faisal, A. A. et Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. https://www.cambridge.org/9781108455145 (M05-001A)
2. James, G., Witten, D., Hastie, T. et Tibshirani, R. (2021). *An Introduction to Statistical Learning*, 2e édition. Springer. https://www.statlearning.com (M05-002A)
3. Avigad, J. et Massot, P. *Mathematics in Lean*. Communauté Lean. https://leanprover-community.github.io (M05-003A)
4. de Moura, L. et Ullrich, S. (2021). The Lean 4 Theorem Prover and Programming Language. *CADE-28*, LNCS 12699. https://link.springer.com/chapter/10.1007/978-3-030-79876-5_37 (M05-003A)

## À valider par Nathan
1. Le prix de la catégorie N (proposition : 120 $, comme les catégories Technique et Éducation), pour publier les pages du site.
2. Les codes M05-001A à M05-003A et leur ordre.
3. Les sources ci-dessus, après lecture.
