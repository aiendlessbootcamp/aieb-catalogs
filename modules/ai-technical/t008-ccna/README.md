# T008 — Série CCNA (réseaux)

Série du parcours **AI Technical** qui couvre les trois niveaux de la certification CCNA de Cisco. Créée le 26 décembre 2026 à la demande de Nathan, pour le groupe d'étudiants qui attend CCNA 1 (LEAD-015, COM-001). Une série T008B pourra suivre pour le CCNP.

| Code | Module | Niveau CCNA | Prix | Volume | Suite |
|---|---|---|---|---|---|
| T008A1 | Les fondamentaux des réseaux (CCNA 1) (Networking Fundamentals, CCNA 1) | CCNA 1 | 120 $ | 20 h, 4 semaines | T008A2 |
| T008A2 | Commutation, routage et sans-fil (CCNA 2) (Switching, Routing and Wireless, CCNA 2) | CCNA 2 | 120 $ | 20 h, 4 semaines | T008A3 |
| T008A3 | Réseaux d’entreprise, sécurité et automatisation (CCNA 3) (Enterprise Networking, Security and Automation, CCNA 3) | CCNA 3 | 120 $ | 20 h, 4 semaines | examen CCNA 200-301 |

## À valider (Nathan, avec le formateur)
- **Prix :** 120 $ par module, tarif confirmé au groupe le 3 décembre 2026 (suivi commercial, LEAD-015). Paiement en 3 × 40 $, accès après le deuxième versement.
- **Volume :** 20 h sur 4 semaines, le format des autres modules ; Cisco compte environ 70 h par cours CCNA (travail personnel compris). À confirmer.
- **Cohortes :** comme tous les modules, chaque premier lundi du mois (règle de Nathan, 26 décembre 2026) ; la date affichée sur le site est calculée automatiquement.
- **Fiches PDF :** les trois fiches (11 pages, même plan que la fiche T001A) sont dans ce dossier, générées depuis les données du site avec `tools/fiche_module.py`. Le QR code mène à la page du module sur le site. Pour les refaire après un changement de texte, voir l'en-tête du script.
- **Site :** pages des trois modules dans la PR 4 de `aiendlessbootcamp.github.io`.

Source du découpage : portfolio Cisco Networking Academy (octobre 2025) : CCNA Introduction to Networks, Switching, Routing and Wireless Essentials, Enterprise Networking, Security and Automation, environ 70 h chacun.

## T008A1 — Les fondamentaux des réseaux (CCNA 1)

*Networking Fundamentals, CCNA 1*

Comprenez comment circulent les données et configurez vos premiers routeurs et commutateurs.

**Pour qui :** Étudiants en réseaux et télécoms, techniciens et curieux qui partent de zéro.

**Prix :** 120 $ par personne · **Volume :** 20 h sur 4 semaines · **Suite :** T008A2

### Objectifs

- Expliquer le chemin d’une donnée : Décrire les modèles OSI et TCP/IP et le rôle de chaque couche, du câble à l’application.
- Configurer ses premiers équipements : Mettre en service un commutateur et un routeur, et sécuriser leur accès.
- Concevoir un plan d’adressage : Calculer des sous-réseaux IPv4 et lire un adressage IPv6.
- Construire et dépanner un petit réseau : Relier des postes, vérifier la connectivité et trouver l’origine d’une panne.

### Ateliers

1. **Architecture des réseaux, modèles OSI et TCP/IP**
   - *Comprendre un réseau de bout en bout* : Que se passe-t-il entre l’envoi d’un message et son arrivée à l’autre bout du monde ?
   - *Modèles OSI et TCP/IP* : Comment les couches se partagent-elles le travail, et pourquoi ce découpage aide à dépanner ?
   - *Réseaux et réalité locale* : À quoi ressemble le réseau d’une PME ou d’un campus de Lubumbashi ?
2. **Ethernet et premiers équipements**
   - *Trames, adresses MAC et commutation* : Comment un commutateur sait-il à quel poste envoyer chaque trame ?
   - *Premières commandes d’un routeur et d’un commutateur* : Comment nommer, configurer et protéger un équipement dès sa mise en service ?
   - *Réseaux et réalité locale* : Câblage, coupures de courant, équipements partagés : comment garder un réseau simple et sûr ?
3. **Adressage IPv4 et IPv6**
   - *Adresses IPv4 et masques* : Comment lire une adresse, son réseau et son masque sans se tromper ?
   - *Calcul de sous-réseaux* : Comment découper un réseau d’entreprise en services, sans gaspiller d’adresses ?
   - *IPv6, l’adressage de demain* : Comment lire et attribuer une adresse IPv6, et pourquoi elle arrive partout ?
4. **Construire et dépanner un petit réseau**
   - *Transport et services* : TCP, UDP, DNS et DHCP : comment un poste obtient son adresse et trouve un site ?
   - *Méthode de dépannage* : Comment trouver une panne avec ping, traceroute et les commandes de vérification ?
   - *Projet* : Concevoir, configurer et documenter le réseau d’une petite entreprise sur simulateur.

## T008A2 — Commutation, routage et sans-fil (CCNA 2)

*Switching, Routing and Wireless, CCNA 2*

Segmentez un réseau en VLAN, rendez-le fiable et sûr, puis ajoutez le Wi-Fi.

**Pour qui :** Ceux qui ont suivi T008A1 ou savent déjà adresser et configurer un petit réseau.

**Prix :** 120 $ par personne · **Volume :** 20 h sur 4 semaines · **Suite :** T008A3

### Objectifs

- Segmenter un réseau : Créer des VLAN, des liaisons trunk et le routage entre VLAN.
- Rendre le réseau fiable : Mettre en place la redondance avec STP, EtherChannel et une passerelle de secours.
- Protéger le réseau local : Distribuer les adresses par DHCP et bloquer les attaques courantes sur les ports.
- Relier et étendre : Configurer un réseau sans fil et des routes statiques, puis dépanner l’ensemble.

### Ateliers

1. **VLAN et liaisons entre commutateurs**
   - *Pourquoi segmenter* : Comment séparer la comptabilité, les étudiants et les invités sur le même matériel ?
   - *Trunks et routage inter-VLAN* : Comment faire circuler plusieurs VLAN sur un seul câble et les faire communiquer ?
   - *Réseaux et réalité locale* : Comment organiser le réseau d’une école ou d’un hôpital qui grandit ?
2. **Redondance et haute disponibilité**
   - *Spanning Tree* : Comment éviter qu’une boucle de câbles ne paralyse tout le réseau ?
   - *EtherChannel* : Comment additionner plusieurs liaisons pour gagner en débit et en sécurité ?
   - *Passerelle de secours* : Que se passe-t-il quand le routeur principal tombe, et comment ne rien perdre ?
3. **Services et sécurité du réseau local**
   - *DHCPv4 et adressage automatique IPv6* : Comment attribuer les adresses sans les saisir poste par poste ?
   - *Sécurité des ports* : Comment empêcher un appareil inconnu de se brancher sur votre réseau ?
   - *Réseaux et réalité locale* : Quelles attaques visent vraiment les réseaux des PME, et comment s’en protéger ?
4. **Sans-fil et routage statique**
   - *Réseaux sans fil* : Comment configurer et sécuriser un réseau Wi-Fi d’entreprise ?
   - *Routes statiques* : Comment indiquer à un routeur le chemin vers les autres réseaux ?
   - *Projet* : Concevoir et configurer le réseau d’un campus sur simulateur, VLAN, redondance et Wi-Fi compris.

## T008A3 — Réseaux d’entreprise, sécurité et automatisation (CCNA 3)

*Enterprise Networking, Security and Automation, CCNA 3*

Routez avec OSPF, sécurisez, reliez des sites distants et automatisez le réseau.

**Pour qui :** Ceux qui ont suivi T008A2 et visent la certification CCNA.

**Prix :** 120 $ par personne · **Volume :** 20 h sur 4 semaines · **Suite :** examen CCNA 200-301 de Cisco

### Objectifs

- Router un réseau d’entreprise : Configurer et vérifier le routage dynamique OSPF.
- Sécuriser l’accès : Filtrer le trafic avec des listes de contrôle d’accès et traduire les adresses avec NAT.
- Relier des sites distants : Comprendre les liaisons étendues, les VPN et la qualité de service.
- Administrer et automatiser : Superviser le réseau, découvrir la virtualisation et piloter les équipements par API.

### Ateliers

1. **Routage dynamique avec OSPF**
   - *Comment les routeurs apprennent les routes* : Pourquoi un protocole de routage remplace des dizaines de routes saisies à la main ?
   - *Configurer OSPF* : Comment mettre en place et vérifier OSPF sur un réseau à plusieurs routeurs ?
   - *Réseaux et réalité locale* : Comment relier les agences d’une banque ou d’une entreprise minière ?
2. **Sécurité du réseau**
   - *Menaces et principes de défense* : Quelles menaces visent un réseau d’entreprise et comment les classer ?
   - *Listes de contrôle d’accès* : Comment autoriser ce qui doit passer et bloquer le reste ?
   - *NAT* : Comment des centaines de postes partagent-ils quelques adresses publiques ?
3. **Réseaux étendus, VPN et qualité de service**
   - *Liaisons étendues* : Comment une entreprise relie-t-elle ses sites, d’une ville à l’autre ?
   - *VPN* : Comment faire passer un trafic privé et chiffré par Internet ?
   - *Qualité de service* : Comment donner la priorité à la voix et à la vidéo quand la bande passante est rare ?
4. **Administration, virtualisation et automatisation**
   - *Superviser le réseau* : Comment suivre l’état des équipements avec la journalisation, l’heure réseau et la supervision ?
   - *Virtualisation et réseaux pilotés par logiciel* : Que changent les contrôleurs et le cloud dans la façon de construire un réseau ?
   - *Automatiser et préparer l’examen* : Comment piloter des équipements par API, puis se préparer à l’examen CCNA ?
