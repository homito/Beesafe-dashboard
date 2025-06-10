# Structuration du projet

Le projet BeesafeDashboard vise à surveiller en temps réel 3 ruches connectées, détecter automatiquement les anomalies critiques (surchauffe, silence, essaimage) et afficher un dashboard interactif et réactif.

## Architecture générale

Le code est organisé selon le pattern **MVC** :

```python
└─src/
    ├─ models/        # gestion des classes métier (ruches, anomalies)
    ├─ controller/    # gestion de l'API, détection et mise à jour des modèles
    ├─ views/         # gestion de l'interface du dashboard (Streamlit)
    ├─ utils/         # utilitaires divers (helpers, logging, configuration)
    └─ main.py        # point d'entrée de l'application
```

## Diagramme UML 
![UML Diagram](../resources/img/uml_conception.png)


## Design patterns utilisés

- **MVC (Model-View-Controller)** : séparation entre la logique métier, l’interface utilisateur et l’orchestration.
- **Singleton** : `HiveManager` centralise la gestion des ruches et garantit une seule instance globale.
- **Strategy** : chaque type d’anomalie (surchauffe, silence, essaimage) est implémenté comme une stratégie interchangeable pour la détection.

## Organisation détaillée

### Models

- **HiveManager** : Singleton, gère l’ensemble des ruches.
- **Hive** : représente une ruche individuelle.
- **Anomaly (interface/abstraite)** : définit la méthode `detect()`.
    - **OverheatAnomaly** : détecte la surchauffe (>37°C pendant 30s).
    - **SilenceAnomaly** : détecte le silence anormal (sound_db < 35 dB, spectre plat, 3 cycles).
    - **SwarmAnomaly** : détecte l’essaimage (activity_out > activity_in + 30, 3 cycles).
- **Context** : permet de changer dynamiquement la stratégie de détection d’anomalie.

### Controllers

- **HiveController** : fait le lien entre l’API, les modèles et la vue. Récupère les données, met à jour les modèles, transmet à la vue.
- **AnomalyDetectionController** : orchestre la détection d’anomalies, utilise les stratégies appropriées, transmet les alertes à la vue.

### Views

- **Dashboard** : interface utilisateur (Streamlit), affiche les données temps réel, les graphes, et les alertes visuelles.

## Fonctionnement global

1. **Collecte** : toutes les 5 secondes, le controller interroge l’API REST pour récupérer les données des 3 ruches.
2. **Mise à jour** : les données sont stockées dans les modèles (`HiveManager`, `Hive`).
3. **Détection** : le controller applique les stratégies d’anomalie sur chaque ruche.
4. **Affichage** : la vue (dashboard) se met à jour automatiquement, affiche les données et les alertes en temps réel.