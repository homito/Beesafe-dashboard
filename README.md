## 🐝 Challenge Technique – Save the Beehive (10–13 juin)
### Groupe 27 - BeesafeDashboard
### HAPPI VODIE Franck Damien, MEZAHI Luqman, MAHIOUT Yoann

![Save the beehive](resources/img/beehive.png)

*Figure: Les 3 ruches connectées*

> « Si l’abeille disparaissait de la surface du globe, l’homme n’aurait plus que quatre années à vivre. »

*Au fil des siècles, les abeilles ont fasciné les civilisations par leur intelligence collective, leur sens de l’organisation, et leur rôle vital dans l’écosystème. Mais aujourd’hui, au cœur du XXI <sup>e</sup> siècle numérique, Apis mellifera est en sursis. Les menaces se multiplient, et avec elles, le besoin d’outils de surveillance intelligents, précis, et réactifs.*

*Certaines menaces sont visibles à l’œil nu, d’autres sont silencieuses, insidieuses, et dévastatrices. Parmi les plus critiques:*

- **🌡️ Stress thermique:** au-delà de 37 °C, la colonie se dérègle, les larves meurent, la cire fond, les abeilles fuient.
- **🔇 Silence anormal:** signe possible d’un empoisonnement massif, d’une colonie morte ou désorganisée, ou d’un effondrement neurologique induit par des pesticides.
- **🕊️ Essaimage:** départ soudain d’une partie de la colonie, parfois naturel, parfois signe de stress majeur ou de surpopulation non gérée.

*Votre rôle, cette semaine, sera de concevoir un système capable de voir, écouter, analyser — et alerter. Votre dashboard ne sera pas un simple graphique interactif: ce sera une sentinelle. Vous êtes les architectes d’une veille apicole augmentée, où chaque surchauffe, chaque silence, chaque envol anormal doit être interprété comme un signal faible, une pulsation du vivant.*

**Bienvenue dans le monde de la BeeTech. Ici, une erreur de seuil peut coûter une reine. À vous de coder juste, et d’écouter le silence.**

**Contexte:** vous êtes en charge de la **surveillance intelligente de 3 ruches connectées**. Chaque ruche envoie des données en temps réel via une API REST centralisée (toutes les 5 secondes).

Votre mission consiste à concevoir un système capable de:

- 📡 Collecter et analyser en direct les données des 3 ruches,
- 🧠 Détecter automatiquement des **anomalies** (surchauffe, silence, essaimage…),
- 📊 Afficher un **dashboard clair et interactif**, pour le monitoring temps réel,
- 🚨 Générer des **alertes visuelles** et/ou **rapports automatisés**.

Vous travaillerez par **binôme** du mardi 10 au vendredi 13 juin inclus. Une **démo live** sera organisée le vendredi avec injection d’anomalies. Vous aurez 5 minutes par binôme pour:

- Présenter votre solution,
- Montrer votre dashboard réactif,
- Expliquer votre logique de détection.

**Langage imposé:** Python  
**Interface:** libre (Streamlit, Flask, CLI, Jupyter…)  
**Rendu attendu:** dépôt GitHub propre avec README, structure de projet, et code commenté

## 📊 Paramètres collectés et interprétation

L’API fournit, toutes les 5 secondes, un état de chaque ruche sous forme de données horodatées. Chaque variable correspond à un indicateur biologique ou comportemental utile pour la surveillance de la colonie:

| Paramètre | Description | Valeurs normales | Utilité |
| --- | --- | --- | --- |
| `temperature` | Température interne de la ruche | 33–36 °C | Surveillance thermique, détection de surchauffe ou de désertion |
| `sound_db` | Niveau sonore global (en décibels) | 40–55 dB | Détection de silence anormal, activité ou stress |
| `sound_spectrum` | Analyse fréquentielle du son (4 bandes) | Répartition équilibrée entre 0 et 1 | Identification de spectres plats (colonie morte ou silencieuse) |
| `activity_in` | Nombre d’abeilles entrées pendant les 5 dernières secondes | 140–170 | Mesure de l’activité de butinage / retour |
| `activity_out` | Nombre d’abeilles sorties pendant les 5 dernières secondes | 130–165 | Mesure de l’activité de sortie ou d’essaimage |

---

## 🌐 Accès à l’API Beehive Live

Une API REST a été mise en place pour simuler les 3 ruches. Chaque ruche envoie des données toutes les **5 secondes**.

### 📥 Requête GET

Pour récupérer les dernières données en direct, effectuez une requête GET vers:

```swift
GET https://beehives-api.esiea.fr/ruches
```

Cette URL retourne un tableau JSON avec les données des **3 ruches simultanément**.

### 📤 Exemple de réponse JSON

```json
[
  {
    "hive_id": "ruche_1",
    "timestamp": "2025-06-10T09:30:15Z",
    "temperature": 34.6,
    "sound_db": 47.2,
    "sound_spectrum": [0.02, 0.15, 0.43, 0.23],
    "activity_in": 153,
    "activity_out": 147
  },
  {
    "hive_id": "ruche_2",
    "timestamp": "2025-06-10T09:30:15Z",
    "temperature": 35.1,
    "sound_db": 44.5,
    "sound_spectrum": [0.03, 0.18, 0.40, 0.22],
    "activity_in": 160,
    "activity_out": 159
  },
  {
    "hive_id": "ruche_3",
    "timestamp": "2025-06-10T09:30:15Z",
    "temperature": 33.9,
    "sound_db": 50.3,
    "sound_spectrum": [0.01, 0.10, 0.48, 0.21],
    "activity_in": 145,
    "activity_out": 148
  }
]
```

Chaque appel retourne l’état actuel des 3 ruches. Votre application devra interroger cette URL toutes les 5 secondes (polling), idéalement de façon asynchrone ou non bloquante, afin de mettre à jour votre dashboard en temps réel sans bloquer l’IHM.

---

## ⚠️ Anomalies à détecter automatiquement

### 🟥 1. Surchauffe de la ruche

- **Critère:** température > 37 °C pendant plus de *30 secondes consécutives*.
- **Conséquence possible:** stress thermique, mortalité, désertification de la ruche.
- **Action recommandée:** alerte + ventilation ou déplacement à l’ombre.

### 🔇 2. Silence anormal

- **Critères combinés:**
	- niveau sonore *(sound\_db)* < 35 dB
	- spectrum quasi-plat *(écart-type < 0.05)*
	- pendant au moins *3 cycles consécutifs* (≈ 15 sec)
- **Hypothèse:** ruche inactive, morte ou capteur défectueux.
- **Action:** inspection terrain ou vérification du capteur.

### 🕊️ 3. Essaimage potentiel

- **Critère:**`activity_out > activity_in + 30` pendant *au moins 3 cycles*.
- **Contexte:** fuite massive d’abeilles, possible division de colonie.
- **Action:** inspection immédiate + équilibrage des cadres si besoin.

---

## 🧱 Patterns recommandés (structure du code)

Pour vous aider à structurer proprement votre projet, plusieurs **design patterns** sont recommandés. Leur usage est libre mais encouragé pour avoir un code lisible, modulaire et maintenable.

### 📐 1. MVC – Model View Controller

- **Model:** stocke les données brutes, historiques, états internes des ruches.
- **View:** interface utilisateur (Streamlit ou Flask), affiche les graphes et alertes.
- **Controller:** interroge l’API, déclenche la détection, orchestre la mise à jour de la vue.

**Conseillé si vous utilisez une interface web.**

### 🔔 2. Observer

Permet de déclencher automatiquement une mise à jour à chaque réception de données.

- Interrogez l’API toutes les 5 secondes via un thread ou timer.
- Chaque mise à jour: stockage + analyse + affichage + alerte si besoin.

### 🧠 3. Strategy

Séparez proprement vos **stratégies de détection d’anomalies**.

- Exemples: seuils fixes, z-score, régression linéaire…
- Permet de changer de stratégie en 1 ligne: `detector = ZScoreDetector()`

### 🗂️ 4. Singleton

Utilisez un objet central (par exemple `HiveManager`) pour gérer:

- Les paramètres globaux (seuils, logs…)
- L’état de chaque ruche
- Les historiques et détections

### 🏭 5. Factory (bonus avancé)

Permet d’instancier dynamiquement des objets selon un fichier de config.

- Exemple: lire un JSON pour choisir automatiquement la stratégie ou les seuils selon la ruche.

Intéressant pour aller plus loin dans l’architecture logicielle.

---

## 📝 Rendu attendu & Soutenance finale

### 📁 Dépôt GitLab (obligatoire)

Chaque binôme doit déposer son projet sur la **forge GitLab de l’ESIEA**, avec:

- Un `README.md` clair expliquant:
- Le fonctionnement global de l’application
	- Les patterns utilisés
	- Les instructions pour lancer le projet
- Un code **structuré**, **commenté** et versionné proprement (branches, commits clairs)
- Au moins 1 issue créée et utilisée dans GitLab

### 🎓 Soutenance finale – Vendredi

Un créneau de **10 minutes par binôme** est prévu, incluant:

- ⏱️ **5 minutes de démo** du dashboard avec explication technique
- ❓ **5 minutes de questions/réponses** avec les encadrants

### 🔴 Monitoring en temps réel (live)

Une session de **monitoring en direct de 1 heure** précédera les soutenances. Pendant cette phase:

- Les 3 ruches virtuelles enverront des données toutes les 5 secondes
- Plusieurs **anomalies simulées** seront injectées aléatoirement
- Votre dashboard doit détecter et **réagir automatiquement** (alertes visibles)

La soutenance s’appuiera sur les performances observées lors de ce monitoring.

### 🎯 Éléments évalués

- Fonctionnalité du dashboard (temps réel, alertes visibles)
- Clarté et propreté du code (structure, patterns, commentaires)
- Capacité à détecter et expliquer les anomalies
- Usage de GitLab (README, branches, issues)
- Clarté de la démo et qualité des réponses orales

### 📊 Grille d’évaluation finale par étudiant (note sur 20)

| 👤 Nom | 👥 Binôme | 📊 Dashboard   (/6) | 🧠 Code & structure   (/5) | 🔧 GitLab & README   (/3) | 🎤 Soutenance   orale (/6) | **✅ Total   /20** | 📝 Commentaires |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Alice Dupont | Alice & Bob |  |  |  |  |  |  |
| Bob Martin | Alice & Bob |  |  |  |  |  |  |

🐝 Que vos boucles soient légères, vos threads dociles, et vos abeilles... toujours vivantes.