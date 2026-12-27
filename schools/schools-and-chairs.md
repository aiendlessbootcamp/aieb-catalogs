# Les écoles d'AIEB, leurs chaires et leurs modules

> Proposition v0.2 du 27 décembre 2026, à discuter avec Nathan puis avec les responsables de chaque chaire. Demandes de Nathan : organiser les écoles avec leurs chaires, et pour chaque école ses modules, afin que la plateforme en tienne compte dès sa conception ; puis proposer l'organisation d'ensemble des écoles et les profils et qualifications des personnes qui tiennent une chaire. Idée d'origine : IDEA-20261216-0054-14 (AIEB en écoles spécialisées, comme Stanford Online). Chantier lié : [AIEB-CAT-001](../backlog/catalog-redesign-agile-dsr.md).
> Rien ici ne change un prix, une date ni un formateur : ce sont des propositions.

## Le principe
- **Une école** regroupe les parcours d'un domaine. Elle a **une chaire**, tenue par **un responsable de chaire** : il porte la feuille de route de l'école, la qualité de ses modules, le choix et l'accompagnement de ses formateurs et mentors, et valide les changements de ses fiches.
- **Une chaire peut couvrir plusieurs écoles** au départ, puis se dédoubler quand un responsable est trouvé. Nathan tient l'École de l'IA et la chaire IA en général.
- **Un parcours** (une série) est une feuille de route pour maîtriser un domaine ; **un module** appartient à une seule école.
- **La catégorie ne change pas** : la lettre du code (T, B, E, ES) donne la catégorie et le prix (Technique 120 $, Business 150 $, Éducation 120 $). L'école est un attribut de plus du module, pas un nouveau code.
- **Tous les modules suivent le même format** : 5 ateliers, deux sprints de deux semaines puis l'atelier de communication, un projet pratique par apprenant ; les cohortes démarrent le premier lundi du mois.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#ffffff", "lineColor": "#9e9e9e", "fontFamily": "Inter, sans-serif"}}}%%
flowchart LR
    A["AIEB"] --> B["École"]
    B --> C["Chaire et son responsable"]
    B --> D["Parcours (série)"]
    D --> E["Module : code, catégorie, prix"]
    E --> F["5 ateliers"]
    E --> G["Cohortes du premier lundi"]
    E -.->|Plus tard| H["Service d'accompagnement"]
    classDef coral fill:#fbe3d6,stroke:#e8a387,color:#3d2b22
    classDef green fill:#e3f1e3,stroke:#9cc79c,color:#22362a
    classDef lavender fill:#ebe6f7,stroke:#b5a8dc,color:#2c2840
    class A,B coral
    class C,D green
    class E,F,G,H lavender
```

## L'organisation d'ensemble

### Qui fait quoi
| Niveau | Qui | Rôle |
|---|---|---|
| **Direction d'AIEB** | Nathan, fondateur | Vision, stratégie, création ou fermeture d'une école, nomination des responsables de chaire |
| **Conseil académique** | Nathan et les responsables de chaire | Cohérence du catalogue entre écoles, format commun des modules, grille des certificats, partage de ce qui marche |
| **Chaire** (une par école au départ) | Le responsable de chaire | Feuille de route de l'école, fiches de ses modules, choix et accompagnement de ses formateurs, qualité des cohortes, signature des certificats |
| **Formateur** | Un par module | Anime les 5 ateliers et suit le projet de chaque apprenant |
| **Mentor de série, mentor pair** | Alumni, selon le parcours de carrière d'`aieb-human-resources` | Allège le formateur, aide les apprenants de la cohorte suivante |
| **Fonctions transverses** | Finance (Merveille), communication et marque (Kerene), opérations (cohortes), plateforme | Servent toutes les écoles : prix, paie, campagnes de saison, ouverture des cohortes, outils |
| **Agents** | Lora et les agents de la plateforme | Préparent fiches, diapos, relances et suivi ; tout ce qui part au nom d'AIEB attend la validation de la bonne personne |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#ffffff", "lineColor": "#9e9e9e", "fontFamily": "Inter, sans-serif"}}}%%
flowchart TB
    A["Direction d'AIEB"] --> B["Conseil académique"]
    B --> C["Chaire de l'IA"]
    B --> D["Chaire de l'Agile et du Management"]
    B --> E["Chaire des Langues"]
    B --> F["Chaire des Réseaux"]
    B --> G["Chaire du Mariage"]
    C --> H["Formateurs et mentors"]
    D --> H
    E --> H
    F --> H
    G --> H
    I["Finance, communication, opérations, plateforme"] -.->|Servent toutes les écoles| B
    classDef coral fill:#fbe3d6,stroke:#e8a387,color:#3d2b22
    classDef green fill:#e3f1e3,stroke:#9cc79c,color:#22362a
    classDef lavender fill:#ebe6f7,stroke:#b5a8dc,color:#2c2840
    class A,B coral
    class C,D,E,F,G green
    class H,I lavender
```

### Le rythme
- **Chaque chaire tient une revue toutes les deux semaines**, au rythme des sprints : où en sont les cohortes, ce que disent les apprenants, ce qu'il faut ajuster.
- **Le conseil académique se réunit aussi toutes les deux semaines**, en court, et décide avant chaque premier lundi quelles cohortes ouvrent.
- Les comptes rendus vont dans Notion et dans le dépôt de l'école, pour que tout reparte à froid.

### Qui valide quoi (proposition pour la matrice de la plateforme)
| Décision | Propose | Valide | Informé |
|---|---|---|---|
| Ouvrir ou fermer une école | Conseil académique | Nathan | Toute l'équipe |
| Nommer un responsable de chaire | Nathan | Nathan, avec le modèle financier de la finance | Conseil académique |
| Créer un module ou changer une fiche | Responsable de chaire | Conseil académique | Communication, opérations |
| Prix d'un module | Règle par catégorie | Nathan (seulement pour une exception) | Finance, communication |
| Choisir le formateur d'un module | Responsable de chaire | Responsable de chaire, avec la preuve financière de la finance | Opérations |
| Ouvrir une cohorte | Opérations | Responsable de chaire | Formateur, communication |
| Délivrer un certificat | Formateur | Responsable de chaire | Apprenant |

### Créer une école
Une école candidate devient une école quand trois conditions sont réunies :
1. **Un responsable de chaire** retenu, avec le profil ci-dessous.
2. **Un premier parcours** d'au moins deux modules au format commun, avec un formateur pour chacun.
3. **Un modèle financier et sa preuve**, qui montrent que l'école tient avec la trésorerie, comme pour tout recrutement (règle de Nathan, 27 décembre 2026).

## Les profils pour tenir une chaire

### Le socle commun à toutes les chaires
- **Expertise de terrain** dans le domaine de l'école, prouvée par des réalisations et non seulement par des diplômes.
- **Pratique réelle de l'Agile** (Scrum ou Kanban) : compétence obligatoire au recrutement chez AIEB.
- **Connaissance de la Design Science Research** et de l'accompagnement orienté projet, comme dans ES001A : guider chaque apprenant sur son propre projet.
- **Capacité à enseigner et à mentorer** : avoir animé des formations, savoir faire parler un apprenant de son idée de projet.
- **Aisance avec le travail agentique** : travailler avec Lora et les agents de la plateforme, relire ce qu'ils produisent.
- **Rigueur et confidentialité** : protéger les données et les projets des apprenants, citer ses sources.
- **Un parcours dans AIEB de préférence** : avoir animé au moins une cohorte comme formateur avant de tenir une chaire.

### Les profils par école
| Chaire | Qualifications attendues |
|---|---|
| **IA** (Nathan) | Ingénierie de l'apprentissage automatique et des agents, recherche appliquée (DSR), conception de modules techniques et d'entreprise |
| **Agile et Management** | Praticien Agile confirmé, idéalement certifié (Scrum Master, Product Owner ou Kanban), expérience de conduite de projets en organisation, formation en management ou MBA ; pour les modules Agile par secteur, un co-formateur du secteur (RH, génie mécanique…) |
| **Langues** | Enseignant de langue étrangère formé au cadre CECR, avec une certification d'enseignement (par exemple CELTA ou TEFL pour l'anglais), expérience de préparation aux examens et aux usages professionnels |
| **Réseaux et Infrastructures** | Certifié CCNA au moins, CCNP de préférence, expérience d'administration de réseaux d'entreprise, idéalement instructeur Cisco Networking Academy |
| **Mariage** | Expérience reconnue de l'accompagnement des couples (pastorale, conseil conjugal), adhésion à la vision du mariage centré sur Jésus portée par l'école, aptitude à travailler avec le partenaire envisagé et avec Wedaya, discrétion absolue sur la vie des couples |
| **Arts visuels** (candidate) | Professionnel du design graphique, de la photographie ou de la vidéo avec un portfolio publié et des clients réels |
| **Finance et Marchés** (candidate) | Expérience des marchés financiers et de leur cadre réglementaire, certification financière reconnue |
| **Sciences et Histoire** (candidate) | Diplôme et expérience d'enseignement ou de recherche dans la discipline, goût pour la vulgarisation sourcée |

### Comment recruter un responsable de chaire
1. **Un profil vivant** par chaire, tenu à jour selon les besoins constatés (règle de Nathan).
2. **Un test de recrutement personnalisé** pour le rôle et ses workflows : culture Agile, connaissance DSR, cas pratique de l'école.
3. **Une cohorte d'essai** comme formateur dans l'école, suivie par Nathan.
4. **La preuve financière** avant la nomination, avec la finance.
5. **La nomination** par Nathan, inscrite dans `aieb-human-resources` (fiche de poste, équipe GitHub, accès de la plateforme).

Pistes, à confirmer par Nathan : Augustin Bakari, déjà formateur d'anglais et de réseaux, pourrait tenir à titre provisoire la chaire des Langues ou celle des Réseaux. Les autres chaires restent à pourvoir ; Nathan les tient par intérim s'il le souhaite.

## Les écoles proposées

| École | Chaire | Parcours et modules | État |
|---|---|---|---|
| **École de l'IA** (School of AI) | Chaire IA : Nathan | **IA technique** : T001A, T002, T003, T004A, T004B, T005A, T005B · **IA pour l'entreprise** : B001A (refondu en B001A1 à A3 sur la chaîne de valeur), B003A, B003B, B004A, B004B · **Ingénierie agentique** : B007A · **IA pour l'éducation** : E001A, E002 · **Accompagnement** : ES001A · **Atelier livre** : BWS001 Everyone Can Cook AI | Ouverte |
| **École de l'Agile et du Management** (School of Agile and Management) | À désigner ; Nathan anime la série Agile | **Agile** : B008A, B008B, B008C1, B008C2 · **Practical MBA** (Practical Business Administration) : modules à venir après le MBA SSBR | Série B008 en préparation |
| **École des Langues** (School of Languages) | À désigner ; formateur actuel de l'anglais : Augustin Bakari | **Anglais** : E006A1 à E006C2 | Ouverte |
| **École des Réseaux et Infrastructures** (School of Networks and Infrastructure) | À désigner | **CCNA** : T008A1 à T008A3 · plus tard CCNP (T008B) | T008 en préparation (PR 1) |
| **École du Mariage** (Wedding School) | À désigner, en lien avec Wedaya | **Mariage** : E008A… (par public : célibataires, en couple, fiancés, mariés, divorcés) · partenariat envisagé avec le ministère Andrew Wommack | À concevoir |

## Écoles candidates, d'après les idées de Nathan
Elles n'ont pas encore de module ; elles se créent quand une chaire et un premier parcours sont prêts.

| École candidate | Idées dans Notion |
|---|---|
| École des Arts visuels (design graphique, photographie, vidéographie) | IDEA-20261216-0054-14 (design graphique avec un expert), IDEA-20261216-0054-13 (photographie, retenue), IDEA-20261216-0054-12 (vidéographie) |
| École de la Finance et des Marchés | IDEA-20261216-0054-15 (trading, bourse de Kinshasa) |
| École des Sciences et de l'Histoire | IDEA-20261225-1846-2 (histoire du monde, sciences naturelles), IDEA-20261224-1825-16 (preuves mathématiques, notation Big O) |

La série sur les preuves mathématiques peut aussi entrer dans l'École de l'IA : à trancher avec la chaire IA.

## Ce que la plateforme doit prévoir
- Une entité **École**, avec sa chaire, son responsable et ses parcours ; un module porte son école et sa catégorie, et son prix suit la catégorie.
- Un **rôle de responsable de chaire** et un **conseil académique** dans la matrice de responsabilité et de validation (tableau « Qui valide quoi ») : chacun valide ce qui touche son école, sans tout faire remonter à Nathan.
- Le **format commun** des modules (5 ateliers, deux sprints, atelier de communication) et le **formulaire Projet** après l'inscription.
- Des écoles qui s'ajoutent sans changer le code, comme les langues de la plateforme.

## À discuter avec Nathan
1. Les noms affichés des écoles, et s'ils se traduisent dans les langues de la plateforme.
2. L'Agile et le Practical MBA dans une même École du Management, ou deux écoles.
3. Qui tient chaque chaire, et si une même personne peut tenir plusieurs chaires au départ.
4. Le rythme du conseil académique : toutes les deux semaines, ou une fois par mois avant l'ouverture des cohortes.
5. Le statut et la rémunération d'un responsable de chaire, à établir dans `aieb-finance` avec sa preuve.
6. E002 (IA pour les apprenants) : code E002A, comme E001A ?
