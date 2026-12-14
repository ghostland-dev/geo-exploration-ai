# Guide d'Installation - Exploration Géologique et Minière IA

## Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Git (pour cloner le repository)

## Installation

### 1. Cloner le repository

```bash
git clone <repository-url>
cd geo-llm
```

### 2. Créer un environnement virtuel (recommandé)

```bash
# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Sur Linux/Mac:
source venv/bin/activate
# Sur Windows:
# venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Vérifier l'installation

```bash
python examples/demo_complete.py
```

## Utilisation

### Interface Web (Streamlit)

Lancer l'application web interactive :

```bash
python run_app.py
```

Ou directement avec Streamlit :

```bash
streamlit run app.py
```

L'application sera accessible sur : http://localhost:8501

### Scripts de démonstration

#### Démonstration complète
```bash
python examples/demo_complete.py
```

#### Notebooks Jupyter
```bash
jupyter notebook notebooks/
```

### Utilisation programmatique

```python
from src.multimodal_analysis import SeismicAnalyzer, GeophysicalAnalyzer
from src.modeling_3d import SubsurfaceModeler, DrillingOptimizer

# Analyse sismique
seismic_analyzer = SeismicAnalyzer()
seismic_data = seismic_analyzer.load_seismic_data("data/seismic.sgy")
attributes = seismic_analyzer.extract_seismic_attributes(seismic_data)

# Modélisation 3D
modeler = SubsurfaceModeler()
model_3d = modeler.create_geological_model(seismic_data, geophysical_data)

# Optimisation des forages
optimizer = DrillingOptimizer()
results = optimizer.optimize_drilling_locations(model_3d, grid_coords)
```

## Structure du Projet

```
geo-llm/
├── src/                          # Code source principal
│   ├── multimodal_analysis/      # Analyse multimodale
│   ├── modeling_3d/             # Modélisation 3D
│   └── visualization/           # Interface utilisateur
├── examples/                    # Scripts de démonstration
├── notebooks/                   # Notebooks Jupyter
├── data/                        # Données d'exemple
├── tests/                       # Tests unitaires
├── docs/                        # Documentation
├── app.py                       # Application Streamlit
├── run_app.py                   # Script de lancement
└── requirements.txt             # Dépendances
```

## Configuration

### Variables d'environnement

Créer un fichier `.env` dans le répertoire racine :

```bash
# Configuration de l'application
STREAMLIT_PORT=8501
STREAMLIT_HOST=localhost

# Configuration des modèles IA
MODEL_CACHE_DIR=./models
LOG_LEVEL=INFO
```

### Configuration Streamlit

Le fichier `.streamlit/config.toml` contient la configuration de l'interface web.

## Dépannage

### Erreurs d'installation

1. **Erreur de dépendances manquantes** :
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

2. **Erreur de permissions** :
   ```bash
   pip install --user -r requirements.txt
   ```

3. **Erreur de version Python** :
   Vérifier que Python 3.8+ est installé :
   ```bash
   python --version
   ```

### Erreurs d'exécution

1. **Module non trouvé** :
   Vérifier que le chemin du projet est correct dans les imports.

2. **Erreur de mémoire** :
   Réduire la résolution de la grille 3D dans `SubsurfaceModeler`.

3. **Erreur de visualisation** :
   Vérifier que les dépendances de visualisation sont installées :
   ```bash
   pip install plotly pyvista vtk
   ```

## Support

Pour obtenir de l'aide :

1. Consulter la documentation dans `docs/`
2. Examiner les exemples dans `examples/`
3. Tester avec les notebooks dans `notebooks/`
4. Vérifier les logs d'erreur

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.
