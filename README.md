# 🐝 BeeSafe Dashboard - Projet technique S06
**Groupe 27** - HAPPI VODIE Franck Damien, MEZAHI Luqman, MAHIOUT Yoann


- pour consulter le sujet complet, voir [resources/sujet.md](resources/sujet.md)
- pour consulter le livrable conception initial, voir [Livrables/conception.md](Livrables/conception.md)
# Installation et démarrage
Pour installer les dépendances avec Poetry, exécutez la commande suivante:
```bash
poetry install
```

Pour démarrer le projet, utilisez la commande suivante:
```bash
poetry run beesafe
```

# Structure du projet
Le projet est organisé selon le modèle **MVC** pour une séparation claire des responsabilités:

```plaintext
src/
    ├─ models/        # Gestion des classes métier (ruches, anomalies)
    ├─ controller/    # Gestion de l'API, détection et mise à jour des modèles
    ├─ views/         # Gestion de l'interface du dashboard (Streamlit)
    ├─ utils/         # Utilitaires divers (helpers, logging, configuration)
    ├─ core/          # Logique principale de l'application
    └─ app.py        # Point d'entrée de l'application
```

## Diagramme UML
![UML Diagram](resources/img/diagram.png)
## Design patterns utilisés
- **MVC (Model-View-Controller)** : Séparation entre la logique métier, l’interface utilisateur et l’orchestration.
- **Singleton** : `HiveManager` centralise la gestion des ruches et garantit une seule instance globale.
- **Strategy** : Chaque type d’anomalie (surchauffe, silence, essaimage) est implémenté comme une stratégie interchangeable pour la détection.

# Fonctionnement global
Le projet BeesafeDashboard vise à surveiller en temps réel 3 ruches connectées, détecter automatiquement les anomalies critiques (surchauffe, silence, essaimage) et afficher un dashboard interactif et réactif.

## Models

- **HiveManager** : Singleton, gère l’ensemble des ruches, centralise les paramètres globaux (seuils, logs) et maintient les historiques.
- **Hive** : représente une ruche individuelle, stocke les données brutes et les états internes.
- **Anomaly (interface/abstraite)** : définit la méthode `detect()` pour les stratégies d'anomalie.
    - **OverheatAnomaly** : détecte la surchauffe (>37°C pendant 30 secondes consécutives).
    - **SilenceAnomaly** : détecte le silence anormal (sound_db < 35 dB, spectre plat, pendant 3 cycles).
    - **SwarmAnomaly** : détecte l’essaimage (activity_out > activity_in + 30, pendant 3 cycles).
- **Context** : permet de changer dynamiquement la stratégie de détection d’anomalie en fonction des besoins.

### Controllers

- **HiveController** : interagit avec l’API pour récupérer les données des ruches, met à jour les modèles (`HiveManager`, `Hive`) et transmet les données à la vue.
- **AnomalyDetectionController** : orchestre la détection d’anomalies en appliquant les stratégies appropriées, génère des alertes et les transmet à la vue.

### Views

- **Dashboard** : interface utilisateur développée avec Streamlit, affiche les données en temps réel, les graphiques interactifs et les alertes visuelles. Permet également de consulter les historiques et de configurer les seuils.

## Fonctionnement global

1. **Collecte** : toutes les 5 secondes, le `HiveController` interroge l’API REST pour récupérer les données des 3 ruches.
2. **Mise à jour** : les données sont stockées dans les modèles (`HiveManager`, `Hive`) pour un accès centralisé et une gestion des historiques.
3. **Détection** : les contrôleurs (`AnomalyDetectionController`, `HiveController`, `AlertController`) collaborent pour appliquer les stratégies d’anomalie sur chaque ruche, déclencher des alertes et gérer leur historique.
4. **Affichage** : le `Dashboard` se met à jour automatiquement pour afficher les données en temps réel, les alertes et les graphiques interactifs.