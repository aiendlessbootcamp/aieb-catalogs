# Les écoles d'AIEB, leurs chaires et leurs modules

> Proposition v0.1 du 27 décembre 2026, à discuter avec Nathan puis avec les responsables de chaque chaire. Demande de Nathan : organiser les écoles avec leurs chaires, et pour chaque école ses modules, afin que la plateforme en tienne compte dès sa conception. Idée d'origine : IDEA-20261216-0054-14 (AIEB en écoles spécialisées, comme Stanford Online). Chantier lié : [AIEB-CAT-001](../backlog/catalog-redesign-agile-dsr.md).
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
- Un **rôle de responsable de chaire** dans la matrice de responsabilité et de validation : il valide ce qui touche les modules de son école (fiches, formateurs, cohortes), sans tout faire remonter à Nathan.
- Le **format commun** des modules (5 ateliers, deux sprints, atelier de communication) et le **formulaire Projet** après l'inscription.
- Des écoles qui s'ajoutent sans changer le code, comme les langues de la plateforme.

## À discuter avec Nathan
1. Les noms affichés des écoles, et s'ils se traduisent dans les langues de la plateforme.
2. L'Agile et le Practical MBA dans une même École du Management, ou deux écoles.
3. Qui tient chaque chaire, et si une même personne peut tenir plusieurs chaires au départ.
4. E002 (IA pour les apprenants) : code E002A, comme E001A ?
