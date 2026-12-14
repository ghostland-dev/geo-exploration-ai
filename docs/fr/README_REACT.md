# 🌍 Application React d'Exploration Géologique et Minière

## Vue d'ensemble

Cette application React moderne remplace l'interface Streamlit par une expérience utilisateur plus riche et interactive. Elle utilise FastAPI comme backend et React avec Material-UI pour le frontend.

## 🚀 Fonctionnalités

### Frontend React
- **Interface moderne** : Material-UI avec thème personnalisé
- **Navigation intuitive** : Sidebar responsive avec icônes
- **Pages spécialisées** :
  - Accueil avec métriques et fonctionnalités
  - Analyse multimodale avec onglets interactifs
  - Modélisation 3D avec visualisation Three.js
  - Optimisation des forages avec tableaux et graphiques
  - Rapports avec export PDF/Excel

### Backend FastAPI
- **API RESTful** : Endpoints pour toutes les fonctionnalités
- **Documentation automatique** : Swagger UI sur `/docs`
- **CORS configuré** : Communication frontend/backend
- **Intégration IA** : Utilise les modules Python existants

## 📁 Structure du Projet

```
geo-llm/
├── frontend/                 # Application React
│   ├── public/
│   ├── src/
│   │   ├── components/       # Composants réutilisables
│   │   │   └── Navbar.tsx
│   │   ├── pages/           # Pages de l'application
│   │   │   ├── HomePage.tsx
│   │   │   ├── MultimodalAnalysisPage.tsx
│   │   │   ├── Modeling3DPage.tsx
│   │   │   ├── DrillingOptimizationPage.tsx
│   │   │   └── ReportsPage.tsx
│   │   ├── App.tsx          # Composant principal
│   │   └── index.tsx        # Point d'entrée
│   ├── package.json
│   └── tsconfig.json
├── backend/                 # API FastAPI
│   └── main.py             # Serveur API principal
├── src/                    # Modules Python existants
├── start_app.py           # Script de démarrage
└── package.json           # Configuration npm racine
```

## 🛠️ Installation et Démarrage

### Prérequis
- Python 3.8+
- Node.js 16+
- npm 8+

### Installation Rapide

```bash
# 1. Cloner le repository
git clone <repository-url>
cd geo-llm

# 2. Installer les dépendances Python
source venv/bin/activate
pip install -r requirements.txt

# 3. Démarrer l'application complète
python start_app.py
```

### Installation Manuelle

```bash
# 1. Backend
source venv/bin/activate
pip install fastapi uvicorn python-multipart
cd backend
python main.py

# 2. Frontend (dans un autre terminal)
cd frontend
npm install
npm start
```

## 🌐 Accès à l'Application

- **Frontend React** : http://localhost:3000
- **Backend API** : http://localhost:8000
- **Documentation API** : http://localhost:8000/docs

## 🎨 Fonctionnalités de l'Interface

### Page d'Accueil
- Métriques en temps réel
- Cartes de fonctionnalités interactives
- Design responsive avec dégradés

### Analyse Multimodale
- Onglets pour chaque type de données
- Paramètres configurables
- Résultats visuels en temps réel
- Fusion des analyses

### Modélisation 3D
- Visualisation interactive avec Three.js
- Contrôles de rotation et zoom
- Affichage des gisements et failles
- Prédiction des dépôts minéraux

### Optimisation des Forages
- Carte interactive des emplacements
- Tableaux détaillés des résultats
- Graphiques de coûts et ROI
- Recommandations personnalisées

### Rapports
- Génération automatique de rapports
- Export PDF/Excel
- Graphiques interactifs
- Données de synthèse

## 🔧 Technologies Utilisées

### Frontend
- **React 18** : Framework JavaScript
- **TypeScript** : Typage statique
- **Material-UI** : Composants UI
- **Three.js** : Visualisation 3D
- **Recharts** : Graphiques
- **React Router** : Navigation

### Backend
- **FastAPI** : Framework Python
- **Uvicorn** : Serveur ASGI
- **Pydantic** : Validation des données
- **CORS** : Communication cross-origin

### Intégration
- **Axios** : Requêtes HTTP
- **Concurrently** : Gestion des processus

## 📊 API Endpoints

### Analyse Multimodale
- `POST /api/seismic/analyze` - Analyse sismique
- `POST /api/geophysical/analyze` - Analyse géophysique
- `POST /api/satellite/analyze` - Analyse satellite
- `POST /api/text/analyze` - Analyse textuelle
- `POST /api/multimodal/fusion` - Fusion multimodale

### Modélisation 3D
- `POST /api/3d/create-model` - Création modèle 3D
- `POST /api/3d/predict-deposits` - Prédiction gisements

### Optimisation Forage
- `POST /api/drilling/optimize` - Optimisation emplacements
- `GET /api/drilling/recommendations` - Recommandations

### Rapports
- `GET /api/reports/multimodal` - Rapport multimodal
- `GET /api/reports/3d` - Rapport 3D
- `GET /api/reports/drilling` - Rapport forage

## 🎯 Avantages par rapport à Streamlit

### Expérience Utilisateur
- **Interface moderne** : Design Material-UI professionnel
- **Navigation fluide** : Routage React sans rechargement
- **Interactivité** : Composants réactifs et animations
- **Responsive** : Adaptation à tous les écrans

### Performance
- **Chargement rapide** : Optimisations React
- **État local** : Gestion d'état efficace
- **API séparée** : Backend indépendant et scalable

### Développement
- **TypeScript** : Sécurité des types
- **Composants modulaires** : Code réutilisable
- **Hot reload** : Développement rapide
- **Outils modernes** : ESLint, Prettier, etc.

### Déploiement
- **Build optimisé** : Fichiers statiques minifiés
- **CDN ready** : Déploiement sur CDN possible
- **Docker** : Containerisation facile
- **CI/CD** : Intégration continue

## 🔄 Migration depuis Streamlit

### Données
- Tous les modules Python existants sont réutilisés
- API FastAPI expose les mêmes fonctionnalités
- Aucune perte de données ou de logique métier

### Interface
- Design complètement repensé
- Composants React plus riches
- Meilleure expérience utilisateur

### Fonctionnalités
- Toutes les fonctionnalités Streamlit sont préservées
- Nouvelles fonctionnalités ajoutées
- Performance améliorée

## 🚀 Déploiement

### Développement
```bash
python start_app.py
```

### Production
```bash
# Build frontend
cd frontend
npm run build

# Serveur backend
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Docker
```dockerfile
# Dockerfile pour l'application complète
FROM node:18-alpine as frontend
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ .
RUN npm run build

FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ ./backend/
COPY src/ ./src/
COPY --from=frontend /app/frontend/build ./frontend/build
EXPOSE 8000
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contribution

1. Fork le repository
2. Créer une branche feature
3. Développer les fonctionnalités
4. Tester avec `npm test`
5. Soumettre une pull request

## 📝 Changelog

### Version 1.0.0 - Migration React
- ✅ Interface React complète
- ✅ Backend FastAPI
- ✅ Visualisation 3D Three.js
- ✅ Composants Material-UI
- ✅ API RESTful
- ✅ Documentation complète

## 📞 Support

Pour toute question ou problème :
- Créer une issue sur GitHub
- Consulter la documentation API : http://localhost:8000/docs
- Vérifier les logs dans la console

---

**Application d'Exploration Géologique et Minière** - Powered by React & FastAPI 🚀
