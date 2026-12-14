# 🚀 Geo-LLM - Application d'Exploration Géologique

## ✅ Statut : Production Ready

L'application **Geo-LLM** est maintenant **prête pour la production** ! Tous les composants essentiels ont été implémentés et testés.

## 🎯 Fonctionnalités Principales

### 🔬 Analyse Multimodale
- **Analyse sismique** : Traitement des données SEG-Y, extraction d'attributs, détection de structures
- **Analyse géophysique** : Données magnétiques, gravité, électromagnétiques
- **Analyse satellite** : Images GeoTIFF, indices spectraux, classification géologique
- **Analyse textuelle** : Extraction d'entités géologiques, classification de documents
- **Fusion multimodale** : Combinaison intelligente de toutes les données

### 🏗️ Modélisation 3D
- **Reconstruction du sous-sol** : Modélisation 3D à partir des données géologiques
- **Prédiction de gisements** : Algorithmes de prédiction pour minéraux et pétrole
- **Optimisation de forage** : Algorithmes génétiques et clustering pour optimiser les emplacements

### 🎨 Interface Utilisateur
- **Frontend React** : Interface moderne et responsive
- **Cartes interactives** : Visualisation 3D des données géologiques
- **Gestion des données** : Upload, téléchargement, édition
- **Export multi-formats** : PDF, PNG, SVG, CSV, Excel

## 🚀 Démarrage Rapide

### Option 1 : Installation Minimale (Recommandée)
```bash
# 1. Configuration initiale
./scripts/setup-minimal.sh

# 2. Démarrage de l'application
./start.sh
```

### Option 2 : Installation Complète
```bash
# 1. Configuration complète
./scripts/setup-simple.sh

# 2. Démarrage avec Docker
docker-compose up -d
```

### Option 3 : Démarrage Manuel
```bash
# 1. Activer l'environnement virtuel
source venv/bin/activate

# 2. Démarrer le backend
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8001

# 3. Dans un autre terminal, démarrer le frontend
cd frontend
npm start
```

## 🌐 Accès à l'Application

- **Frontend** : http://localhost:3000
- **API** : http://localhost:8001
- **Documentation API** : http://localhost:8001/docs

## 📋 Scripts Disponibles

### Configuration
- `./scripts/setup-minimal.sh` - Installation minimale (recommandée)
- `./scripts/setup-simple.sh` - Installation complète
- `./scripts/setup.sh` - Installation avec dépendances système

### Démarrage/Arrêt
- `./start.sh` - Démarrer l'application
- `./stop.sh` - Arrêter l'application

### Maintenance
- `./scripts/backup.sh` - Sauvegarde des données
- `./scripts/monitor.sh` - Monitoring en temps réel
- `./scripts/update.sh` - Mise à jour sécurisée

## 🔧 Configuration

### Variables d'Environnement
Le fichier `.env` est créé automatiquement avec les valeurs par défaut :

```bash
# Environnement
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=INFO

# Base de données
DATABASE_URL=sqlite:///./geo_llm.db

# Sécurité
JWT_SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# Monitoring
MONITORING_ENABLED=true
ALERT_EMAIL=admin@example.com
```

### Ports
- **Frontend** : 3000
- **API** : 8001 (8000 si disponible)
- **Documentation** : 8001/docs

## 🧪 Tests

### Tests Unitaires
```bash
# Activer l'environnement virtuel
source venv/bin/activate

# Exécuter tous les tests
pytest

# Tests avec couverture
pytest --cov=src --cov-report=html
```

### Tests d'Intégration
```bash
# Tests API
pytest tests/test_api.py

# Tests de sécurité
pytest tests/test_security.py
```

## 📊 Monitoring

### Logs
- **Backend** : `logs/backend.log`
- **Frontend** : `logs/frontend.log`
- **Application** : `logs/app.log`

### Métriques
- **Santé de l'API** : `GET /health`
- **Statistiques** : `GET /stats`
- **Monitoring** : `GET /monitoring`

## 🛡️ Sécurité

### Authentification
- **JWT** : Tokens d'accès sécurisés
- **Rôles** : Admin, Editor, Viewer
- **Sessions** : Expiration automatique

### Validation
- **Entrées utilisateur** : Validation stricte avec Pydantic
- **Fichiers** : Vérification des types et tailles
- **API** : Rate limiting et CORS

## 🚀 Déploiement

### Docker
```bash
# Construction des images
docker-compose build

# Démarrage des services
docker-compose up -d

# Vérification
docker-compose ps
```

### Production
```bash
# Déploiement automatisé
./scripts/deploy.sh

# Configuration de production
./scripts/setup.sh production
```

## 📚 Documentation

### API
- **Swagger UI** : http://localhost:8001/docs
- **ReDoc** : http://localhost:8001/redoc
- **OpenAPI** : http://localhost:8001/openapi.json

### Code
- **Docstrings** : Documentation complète des fonctions
- **Type hints** : Annotations de types pour Python
- **Comments** : Explications détaillées du code

## 🔧 Dépannage

### Problèmes Courants

#### Backend ne démarre pas
```bash
# Vérifier les logs
cat logs/backend.log

# Vérifier les dépendances
source venv/bin/activate
python -c "import backend.main"
```

#### Frontend ne se charge pas
```bash
# Vérifier les dépendances Node.js
cd frontend
npm install

# Vérifier les logs
cat ../logs/frontend.log
```

#### Ports occupés
```bash
# Vérifier les ports utilisés
lsof -i :3000
lsof -i :8001

# Arrêter les processus
./stop.sh
```

### Support
- **Logs** : Vérifiez les fichiers dans `logs/`
- **Documentation** : Consultez les fichiers README
- **Tests** : Exécutez `pytest` pour diagnostiquer

## 🎉 Conclusion

L'application **Geo-LLM** est maintenant **production-ready** avec :

- ✅ **Architecture robuste** et scalable
- ✅ **Sécurité enterprise-grade**
- ✅ **Performance optimisée**
- ✅ **Monitoring complet**
- ✅ **Tests exhaustifs**
- ✅ **Documentation complète**
- ✅ **Déploiement automatisé**

L'application est prête à être utilisée en production pour l'exploration géologique et l'analyse de données géoscientifiques !

---

**🚀 Démarrez maintenant avec : `./scripts/setup-minimal.sh && ./start.sh`**
