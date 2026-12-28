# AIEB-CAT-001 — Refondre le catalogue en Agile Design Science Research

- **Statut** : en cours, plan v0.3 du 28 décembre 2026 : format des modules et crédits décidés par Nathan ; fiches B04-008A et B04-008B écrites (ACT-20261227-1855)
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
- **B001A et E001A sont deux modules différents** (Nathan, 27 décembre 2026) : B001A AI Adoption for Enterprises, E001A AI for Educators. La refonte sur la chaîne de valeur porte sur l'adoption de l'IA par les entreprises, donc sur **B001A** (son atelier 02 est déjà « VSM et optimisation de la chaîne de valeur »).
- **La relecture critique du code d'agent** est déjà à moitié dans B007A : atelier 04 « Sécurité et évaluation des agents ».
- **Règle des cohortes** : toutes les cohortes démarrent le premier lundi du mois (Nathan, 26 décembre 2026).

## Décisions de Nathan (27 décembre 2026, 19 h 27)
1. **Série Agile = B008** : B008A, B008B, B008C1, B008C2.
2. **Prix fixés par catégorie** : Éducation 120 $, Technique 120 $, Business 150 $. La série Agile est en B, donc **150 $** par module.
3. **Format de tous les modules** : **5 ateliers** ; le 5e atelier couvre naturellement l'activité « communiquer » du DSRM.
4. **Rythme** : **deux sprints de deux semaines** = ateliers 01 à 04 ; puis l'**atelier 05 de communication** (démonstrations et présentations), avec une semaine de plus, comme le mois prévu en plus pour les soutenances ES001A.
5. **Apprenant sans projet** : c'est une occasion de lui en donner un ; en général chacun a une idée de projet qu'il suffit de faire parler. Le projet se recueille dans un **formulaire Projet, après l'inscription**, avant le début de la cohorte ou au tout début, **jamais dans le formulaire du test de niveau** (les personnes pourraient croire qu'on va leur prendre leur projet).
6. **B001A ≠ E001A** (voir plus haut).
7. **École du Mariage** : catégorie Éducation, donc série **E008** (E008A…). L'organisation des écoles et de leurs chaires fait l'objet d'une proposition à part : [`schools/schools-and-chairs.md`](../schools/schools-and-chairs.md).

## Décision de Nathan (28 décembre 2026) : volume et crédits
- **20 h encadrées** par module : **5 ateliers de 4 h**, l'atelier 05 de communication compris. Le site, les fiches et les formulaires annoncent déjà 20 h : rien à corriger.
- **40 h de travail sur le projet** pendant les deux sprints, entre les ateliers.
- **Un module = 60 h de travail = 2 crédits.** Repères : ECTS, 1 crédit = 25 à 30 h de travail, 60 crédits par an (guide ECTS 2015, p. 10) ; LMD du CAMES, 30 crédits par semestre ; aux États-Unis, 1 credit hour ≈ 45 h (34 CFR 600.2).
- Ces crédits sont ceux d'AIEB : une université ne les reconnaît qu'avec une convention, ou après l'agrément du ministère visé par Nathan.

## Le principe commun à tous les modules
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
| 05 (semaine des démonstrations) | 6. Communiquer | Démonstration devant la cohorte ou un jury |

Les ateliers 01-02 forment le sprint 1 et les ateliers 03-04 le sprint 2, chacun de deux semaines, avec une revue de sprint à la fin. Quand l'évaluation déçoit, l'apprenant revient aux activités 1 ou 2 : c'est une itération prévue, notée dans le journal.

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
| **Entreprise** | B003A/B, B004A/B | Le projet devient un processus RH ou financier de l'organisation de l'apprenant ; passage à 5 ateliers | 4 |
| **Technique** | T001A à T005B, T008A1 à A3 | Le projet de fin de module générique (par exemple « réseau d'une petite entreprise sur simulateur » en T008A1) devient le projet de l'apprenant, présent dès l'atelier 01 | 5 |
| **Éducation** | E006A1 à C2 | Peu de changement : la valeur est déjà précise ; le projet devient un objectif de communication réel (entretien, exposé, mémoire) | 6 |
| **Éducation** | E001, E002 | Pas encore de fiche : les concevoir directement en Agile DSR | 7 |
| **Service** | ES001A | Déjà le modèle ; rien ne change | — |
| **École du Mariage (nouvelle)** | à créer | Voir plus bas | 8 |

## Série Agile B008 (150 $ par module)
Nathan anime ces ateliers. Chaque module : 5 ateliers, deux sprints de deux semaines puis l'atelier de communication ; le projet de l'apprenant est mené en sprints pendant le module lui-même.

| Code | Module (nom provisoire) | Valeur précise à la fin du module |
|---|---|---|
| B008A | Agile Project Management Fundamentals | Son projet conduit en Scrum ou en Kanban : backlog, deux sprints menés, revue et rétrospective faites |
| B008B | Agile Software Development | Son logiciel livré en petits incréments, avec tests écrits d'abord et intégration continue |
| B008C1 | Agile for HR | Un processus RH de son organisation (recrutement, intégration) conduit en sprints, avec ses mesures |
| B008C2 | Agile for Mechanical Engineering | Un projet de conception mécanique découpé en itérations courtes, avec prototypes évalués |

D'autres secteurs pourront suivre (finance, éducation, santé). La connaissance pratique de l'Agile devient aussi une compétence obligatoire au recrutement : ce point relève d'`aieb-human-resources`.

## B001A retravaillé sur la chaîne de valeur (esquisse)
Trois modules successifs (B001A1 à B001A3, 150 $ chacun, sur le modèle E006A1… et T008A1…), chacun avec une valeur précise sur l'organisation de l'apprenant. Le nombre de modules reste à confirmer par Nathan.

| Module (nom provisoire) | Valeur précise à la fin du module |
|---|---|
| 1. Maturité et chaîne de valeur | Diagnostic de maturité IA, chaîne de valeur de l'entreprise et cartes du flux de valeur (état actuel, état futur) d'un processus clé |
| 2. Données et gouvernance de l'IA | Carte des flux de données, charte d'usage de l'IA, données sensibles repérées, procédure de retour arrière |
| 3. Déploiement et pilotage | Un premier cas d'usage déployé sur l'étape la plus lente, avec ses mesures avant et après, et une revue critique collective |

Les chaînes de valeur par niveau (entreprise, puis par équipe ou par rôle, avec entrées et sorties) relient ce parcours au module « Value Chain » de la plateforme et à Lora Business Platform : cette partie appartient au fil de la plateforme.

## École du Mariage, série E008 (esquisse)
- Catégorie Éducation (120 $ par module). Une école d'AIEB, avec des modules sur le mariage, pour enseigner et préparer sincèrement les couples. Elle reprend l'offre Wedaya « mariage centré sur Jésus » et son programme par public (célibataires, en couple, fiancés, mariés, divorcés).
- Partenariat envisagé avec le ministère Andrew Wommack, à Lubumbashi et à l'international : contacts, forme et présence locale à vérifier ; partenariat confidentiel tant que rien n'est signé (I9).
- Le projet de l'apprenant est son propre projet de couple ou de mariage : ses fiches restent dans le Drive confidentiel, jamais dans Git.
- Tout verset cité est vérifié (Louis Segond 1910) avant usage.
- Le copilote Wedaya est prévenu par Notion (règle commune 11).

## Autres candidats notés
- Un module sur la sauvegarde du contexte des agents et la reprise à froid, une fois le processus éprouvé sur la plateforme (message de Nathan du 27 décembre 2026).

## Ordre de travail
Une modification à la fois, une PR par étape, dans l'ordre du tableau : la série B008 d'abord, car Nathan peut l'animer tout de suite. Chaque fiche est d'abord écrite en Markdown dans ce dépôt (comme T008), puis les PDF sont refaits avec `tools/fiche_module.py` (PR 1), au décor de la saison, et les diapos livrées aussi en Google Slides. Le formulaire Projet est conçu avec la première fiche.

## Prochaine action
Fiches B04-008A et B04-008B écrites ([`modules/ai-for-enterprises/b008-agile/README.md`](../modules/ai-for-enterprises/b008-agile/README.md)) avec le modèle du formulaire Projet ([`backlog/project-form.md`](project-form.md)), à relire par Nathan. Ensuite : B04-008C1 et B04-008C2, puis le découpage de B001A.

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
| Commission européenne (2015), Guide d'utilisation ECTS | https://education.ec.europa.eu/sites/default/files/document-library-docs/ects-users-guide_fr.pdf | À lire (relecture demandée dans Notion) |
| CAMES, Manuel LMD | https://www.lecames.org/wp-content/uploads/2023/11/Manuel_LMD_CAMES.pdf | À lire (relecture demandée dans Notion) |
| 34 CFR 600.2, définition du credit hour | https://www.ecfr.gov/current/title-34/subtitle-B/chapter-VI/part-600/subpart-A/section-600.2 | À lire (relecture demandée dans Notion) |
| Essai DSR ES001A 1226A (modèle de la fiche sujet et du journal) | `es001a-ai-thesis-and-applied-research/docs/method/dsr-trial-1226a.md` | Document interne |
