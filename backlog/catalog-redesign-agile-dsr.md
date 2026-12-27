# AIEB-CAT-001 — Refondre le catalogue en Agile Design Science Research

- **Statut** : ouvert, plan v0.1 du 27 décembre 2026, à valider par Nathan (ACT-20261227-1855)
- **Domaine** : pédagogie
- **Équipe** : management (Nathan Bangwa)
- **Bloque** : les nouvelles fiches (série Agile, B001A découpé, École du Mariage) et la mise à jour des fiches existantes
- **Idées liées (Notion, base Idées)** : IDEA-20261227-1433-3 (catalogue en Agile DSR), IDEA-20261216-0054-8 (projet de l'apprenant), IDEA-20261227-1433-2 (légitimer par DSRM et Agile), IDEA-20261216-0054-16 (DSR par défaut), IDEA-20261227-1855 (série Agile), IDEA-20261227-1855-2 (B001A et chaîne de valeur), IDEA-20261227-1855-3 (École du Mariage)
- **Demande d'origine** : message de Nathan du 27 décembre 2026 (relecture de l'architecture de la plateforme), passages sur « A Nominal Process », la série Agile, E001A et la Wedding School

## Question
Comment faire de chaque module un accompagnement orienté projet, en Agile Design Science Research, où chaque apprenant avance sur **son propre projet**, tout en gardant 4 ou 5 ateliers par module, 20 h et un module par mois au plus ?

## Ce qu'on sait
- **Le modèle existe déjà** : l'accompagnement ES001A. Chaque apprenant a une fiche sujet (rubrique 07 « Artefact et évaluation »), tient un journal de conception, et chaque atelier est un sprint qui finit par une revue en séance (`es001a-ai-thesis-and-applied-research/docs/method/dsr-trial-1226a.md`, DEC-010).
- **Les fiches actuelles** (PDF V0926) suivent toutes le même plan : 4 ateliers (5 pour B007A), un projet de fin de module générique ou des « cas pratiques adaptés ». Volume affiché : **20 h** pour E006 et B007A, **15 h** pour B001A, B003, B004 et T001 à T005.
- **« E001A » dans le message de Nathan** désigne, d'après son contenu, le module **B001A AI Adoption for Enterprises** (son atelier 02 est « VSM et optimisation de la chaîne de valeur »). Dans le catalogue, E001 est « IA pour les éducateurs ». À confirmer par Nathan.
- **La relecture critique du code d'agent** est déjà à moitié dans B007A : atelier 04 « Sécurité et évaluation des agents ».
- **Règle des cohortes** : toutes les cohortes démarrent le premier lundi du mois (Nathan, 26 décembre 2026).

## Le principe commun à tous les modules (proposé)
1. **Un parcours = une feuille de route** pour maîtriser un domaine : une série de modules ordonnés, chacun avec une valeur précise et mesurable, comme la série d'anglais E006 (un niveau CECR par module).
2. **Un projet pratique par apprenant**, à la place du projet fil rouge ou du cas d'étude de type terrain de jeu. À l'inscription, l'apprenant remplit une **fiche projet** courte, tirée de la fiche sujet ES001A v2 : problème, artefact visé, critères d'évaluation écrits avant de construire.
3. **Chaque atelier est un sprint Agile DSR** : le concept de l'atelier, puis son application au projet de chacun, puis une revue en séance et dix minutes sur ce qu'on a appris. L'apprenant tient un **journal de conception**, une page par atelier.
4. **Les six activités du DSRM** (Peffers et coll., 2007) se répartissent sur les ateliers :

| Atelier | Activités DSRM | Ce que l'apprenant apporte à la revue |
|---|---|---|
| 01 | 1. Identifier le problème, 2. Définir les objectifs de la solution | Fiche projet complète, critères mesurables |
| 02 | 3. Concevoir et développer (première itération) | Conception provisoire de l'artefact |
| 03 | 3. Développer (itération suivante), 4. Démontrer | L'artefact qui tourne sur son cas réel |
| 04 | 5. Évaluer | Mesure face aux critères de l'atelier 01, retours des pairs |
| 05 (si le module en a 5) | 6. Communiquer | Démonstration devant la cohorte ou un jury |

Dans un module à 4 ateliers, l'activité 6 se fait en fin d'atelier 04. Quand l'évaluation déçoit, l'apprenant revient aux activités 1 ou 2 : c'est une itération prévue, notée dans le journal.

5. **Le certificat** porte sur l'artefact évalué, avec la grille du module : c'est ce qui donne du poids au certificat (IDEA-20261227-1433-2).
6. **Les supports gardent des exemples**, génériques et fictifs, pour expliquer le concept ; le projet de l'apprenant sert à l'appliquer. Aucun projet réel d'apprenant dans Git (I2) : fiches et journaux restent dans le Drive `learners-confidential`.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#ffffff", "lineColor": "#9e9e9e", "fontFamily": "Inter, sans-serif"}}}%%
flowchart LR
    A["Fiche projet de l'apprenant"] --> B["Concept de l'atelier"]
    B --> C["Application à son projet"]
    C --> D["Revue en séance"]
    D --> E["Journal de conception"]
    E -->|Atelier suivant| B
    D -.->|Évaluation décevante| A
    E --> F["Artefact évalué et certificat"]
    classDef coral fill:#fbe3d6,stroke:#e8a387,color:#3d2b22
    classDef green fill:#e3f1e3,stroke:#9cc79c,color:#22362a
    classDef lavender fill:#ebe6f7,stroke:#b5a8dc,color:#2c2840
    class A,F coral
    class B,C green
    class D,E lavender
```

## Ce qui change, parcours par parcours
| Parcours | Modules | Ce qui change | Ordre |
|---|---|---|---|
| **Série Agile (nouvelle)** | à créer | Voir plus bas ; animée par Nathan | 1 |
| **Entreprise** | B001A | Retravaillé sur la modélisation de la chaîne de valeur et découpé en modules successifs (plus bas) | 2 |
| **Entreprise** | B007A | Atelier 04 : ajouter la relecture critique du code d'agent, comme compétence pratiquée sur les PR de son propre projet (grille de relecture, niveau de risque, tests visibles) | 3 |
| **Entreprise** | B003A/B, B004A/B | Le projet devient un processus RH ou financier de l'organisation de l'apprenant ; 15 h passent à 20 h si Nathan le décide | 4 |
| **Technique** | T001A à T005B, T008A1 à A3 | Le projet de fin de module générique (par exemple « réseau d'une petite entreprise sur simulateur » en T008A1) devient le projet de l'apprenant, présent dès l'atelier 01 | 5 |
| **Éducation** | E006A1 à C2 | Peu de changement : la valeur est déjà précise ; le projet devient un objectif de communication réel (entretien, exposé, mémoire) | 6 |
| **Éducation** | E001, E002 | Pas encore de fiche : les concevoir directement en Agile DSR | 7 |
| **Service** | ES001A | Déjà le modèle ; rien ne change | — |
| **École du Mariage (nouvelle)** | à créer | Voir plus bas | 8 |

## Série Agile (esquisse, codes et prix à décider)
Nathan anime ces ateliers. Chaque module : 4 ateliers, 20 h, un mois ; le projet de l'apprenant est mené en sprints pendant le module lui-même.

| Module (nom provisoire) | Valeur précise à la fin du module |
|---|---|
| Agile Project Management Fundamentals | Son projet conduit en Scrum ou en Kanban : backlog, deux sprints menés, revue et rétrospective faites |
| Agile Software Development | Son logiciel livré en petits incréments, avec tests écrits d'abord et intégration continue |
| Agile for HR | Un processus RH de son organisation (recrutement, intégration) conduit en sprints, avec ses mesures |
| Agile for Mechanical Engineering | Un projet de conception mécanique découpé en itérations courtes, avec prototypes évalués |

D'autres secteurs pourront suivre (finance, éducation, santé). La connaissance pratique de l'Agile devient aussi une compétence obligatoire au recrutement : ce point relève d'`aieb-human-resources`.

## B001A retravaillé sur la chaîne de valeur (esquisse)
Trois modules successifs, chacun avec une valeur précise sur l'organisation de l'apprenant :

| Module (nom provisoire) | Valeur précise à la fin du module |
|---|---|
| 1. Maturité et chaîne de valeur | Diagnostic de maturité IA, chaîne de valeur de l'entreprise et cartes du flux de valeur (état actuel, état futur) d'un processus clé |
| 2. Données et gouvernance de l'IA | Carte des flux de données, charte d'usage de l'IA, données sensibles repérées, procédure de retour arrière |
| 3. Déploiement et pilotage | Un premier cas d'usage déployé sur l'étape la plus lente, avec ses mesures avant et après, et une revue critique collective |

Les chaînes de valeur par niveau (entreprise, puis par équipe ou par rôle, avec entrées et sorties) relient ce parcours au module « Value Chain » de la plateforme et à Lora Business Platform : cette partie appartient au fil de la plateforme.

## École du Mariage (esquisse)
- Une école d'AIEB, avec des modules sur le mariage, pour enseigner et préparer sincèrement les couples. Elle reprend l'offre Wedaya « mariage centré sur Jésus » et son programme par public (célibataires, en couple, fiancés, mariés, divorcés).
- Partenariat envisagé avec le ministère Andrew Wommack, à Lubumbashi et à l'international : contacts, forme et présence locale à vérifier ; partenariat confidentiel tant que rien n'est signé (I9).
- Le projet de l'apprenant est son propre projet de couple ou de mariage : ses fiches restent dans le Drive confidentiel, jamais dans Git.
- Tout verset cité est vérifié (Louis Segond 1910) avant usage.
- Le copilote Wedaya est prévenu par Notion (règle commune 11).

## Autres candidats notés
- Un module sur la sauvegarde du contexte des agents et la reprise à froid, une fois le processus éprouvé sur la plateforme (message de Nathan du 27 décembre 2026).

## Options et recommandation
Avancer **une modification à la fois, une PR par étape**, dans l'ordre du tableau : la série Agile d'abord, car Nathan peut l'animer tout de suite. Chaque fiche est d'abord écrite en Markdown dans ce dépôt (comme T008), puis les PDF sont refaits avec `tools/fiche_module.py` (PR 1), au décor de la saison, et les diapos livrées aussi en Google Slides.

### Ce que Nathan décide
1. **Codes de la série Agile** : par exemple une série B008 dans le pilier Entreprise (B008A, B008B, B008C1, B008C2), ou un nouveau pilier.
2. **Prix** de chaque nouveau module (aucun prix inventé, I5).
3. **Volume** : passer tous les modules à 15 h vers 20 h, ou garder 15 h là où c'est le cas.
4. **Rythme** : un atelier par semaine et une revue à chaque atelier, ou deux sprints de deux semaines par module (revues aux ateliers 02 et 04).
5. **Apprenant sans projet** : lui proposer un problème réel d'une entreprise partenaire ou d'AIEB, ou exiger un projet à l'inscription.
6. **B001A** : trois modules, deux, ou un seul refondu ; « E001A » est-il bien B001A ?
7. **École du Mariage** : portée par AIEB, par Wedaya, ou les deux ; nom affiché ; qui contacte le ministère Andrew Wommack.

## Prochaine action
Relecture de ce plan par Nathan (ACT-20261227-1855), puis les fiches de la série Agile dès qu'il a choisi les codes et les prix.

## Sources
| Source | Lien | Statut |
|---|---|---|
| Peffers, Tuunanen, Rothenberger et Chatterjee (2007), A Design Science Research Methodology for Information Systems Research, JMIS 24(3) | https://doi.org/10.2753/MIS0742-1222240302 | Source de confiance (lue par Nathan) |
| DORA (2025), State of AI-assisted Software Development | https://drive.google.com/file/d/1g3h7NhavOIw0G3xBUsfCsznRjGnfsnqT/view | Source de confiance (lue par Nathan) |
| Conboy, Gleasure et Cullina (2015), Agile Design Science Research, DESRIST 2015 | https://link.springer.com/chapter/10.1007/978-3-319-18714-3_11 | À lire (SRC-20261219-1714-3) |
| Schwaber et Sutherland (2020), The Scrum Guide | https://scrumguides.org/scrum-guide.html | À lire |
| Beck et coll. (2001), Manifeste pour le développement Agile de logiciels | https://agilemanifesto.org/ | À lire |
| Vacanti et Coleman (2020), The Kanban Guide | https://kanbanguides.org/the-kanban-guide/2020.12 | À lire |
| Rother et Shook (1999), Learning to See: Value Stream Mapping to Add Value and Eliminate Muda, Lean Enterprise Institute | https://www.lean.org/store/book/learning-to-see/ | À lire |
| Porter (1985), Competitive Advantage: Creating and Sustaining Superior Performance, Free Press (rééd. Simon & Schuster) | https://www.simonandschuster.com/books/Competitive-Advantage/Michael-E-Porter/9780743260879 | À lire |
| Essai DSR ES001A 1226A (modèle de la fiche sujet et du journal) | `es001a-ai-thesis-and-applied-research/docs/method/dsr-trial-1226a.md` | Document interne |
