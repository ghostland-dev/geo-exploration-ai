#!/bin/bash

# Script de configuration simplifiée pour l'application Geo-LLM
# Usage: ./scripts/setup-simple.sh [environment]

set -e

# Configuration par défaut
ENVIRONMENT=${1:-development}
PROJECT_DIR=$(pwd)
VENV_DIR="$PROJECT_DIR/venv"
REQUIREMENTS_FILE="$PROJECT_DIR/requirements.txt"
FRONTEND_DIR="$PROJECT_DIR/frontend"

# Couleurs pour les logs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Fonctions utilitaires
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Vérifier les prérequis système
check_system_requirements() {
    log_info "Vérification des prérequis système..."
    
    # Vérifier Python 3.9+
    if ! command -v python3 &> /dev/null; then
        log_error "Python 3.9+ n'est pas installé"
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
    
    if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 9 ]); then
        log_error "Python 3.9+ requis, version actuelle: $PYTHON_VERSION"
        exit 1
    fi
    
    # Vérifier pip
    if ! command -v pip3 &> /dev/null; then
        log_error "pip3 n'est pas installé"
        exit 1
    fi
    
    # Vérifier Node.js 18+
    if ! command -v node &> /dev/null; then
        log_error "Node.js 18+ n'est pas installé"
        exit 1
    fi
    
    NODE_VERSION=$(node --version | cut -d'v' -f2)
    NODE_MAJOR=$(echo $NODE_VERSION | cut -d. -f1)
    
    if [ "$NODE_MAJOR" -lt 18 ]; then
        log_error "Node.js 18+ requis, version actuelle: $NODE_VERSION"
        exit 1
    fi
    
    # Vérifier npm
    if ! command -v npm &> /dev/null; then
        log_error "npm n'est pas installé"
        exit 1
    fi
    
    # Vérifier Docker (optionnel)
    if ! command -v docker &> /dev/null; then
        log_warning "Docker n'est pas installé (optionnel pour le développement)"
    fi
    
    # Vérifier Docker Compose (optionnel)
    if ! command -v docker-compose &> /dev/null; then
        log_warning "Docker Compose n'est pas installé (optionnel pour le développement)"
    fi
    
    log_success "Prérequis système vérifiés"
}

# Créer l'environnement virtuel Python
create_python_venv() {
    log_info "Création de l'environnement virtuel Python..."
    
    if [ -d "$VENV_DIR" ]; then
        log_warning "Environnement virtuel existant détecté"
        read -p "Voulez-vous le recréer? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            rm -rf "$VENV_DIR"
        else
            log_info "Utilisation de l'environnement virtuel existant"
            return 0
        fi
    fi
    
    python3 -m venv "$VENV_DIR"
    log_success "Environnement virtuel créé"
}

# Activer l'environnement virtuel
activate_venv() {
    log_info "Activation de l'environnement virtuel..."
    source "$VENV_DIR/bin/activate"
    log_success "Environnement virtuel activé"
}

# Installer les dépendances Python
install_python_dependencies() {
    log_info "Installation des dépendances Python..."
    
    # Mettre à jour pip
    pip install --upgrade pip
    
    # Installer les dépendances
    if [ -f "$REQUIREMENTS_FILE" ]; then
        pip install -r "$REQUIREMENTS_FILE"
        log_success "Dépendances Python installées"
    else
        log_error "Fichier requirements.txt non trouvé"
        exit 1
    fi
}

# Installer les dépendances Node.js
install_node_dependencies() {
    log_info "Installation des dépendances Node.js..."
    
    # Installer les dépendances racines
    if [ -f "package.json" ]; then
        npm install
        log_success "Dépendances racines installées"
    fi
    
    # Installer les dépendances du frontend
    if [ -d "$FRONTEND_DIR" ] && [ -f "$FRONTEND_DIR/package.json" ]; then
        cd "$FRONTEND_DIR"
        npm install
        cd "$PROJECT_DIR"
        log_success "Dépendances frontend installées"
    else
        log_warning "Répertoire frontend non trouvé"
    fi
}

# Configurer l'environnement
configure_environment() {
    log_info "Configuration de l'environnement..."
    
    # Créer le fichier .env s'il n'existe pas
    if [ ! -f ".env" ]; then
        cat > .env << EOF
# Configuration de l'environnement
ENVIRONMENT=$ENVIRONMENT
DEBUG=true
LOG_LEVEL=INFO

# Base de données
DATABASE_URL=sqlite:///./geo_llm.db
# Pour PostgreSQL: DATABASE_URL=postgresql://geo_user:password@localhost:5432/geo_llm

# Redis
REDIS_URL=redis://localhost:6379

# Sécurité
JWT_SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# Monitoring
MONITORING_ENABLED=true
ALERT_EMAIL=admin@example.com

# Uploads
UPLOAD_DIR=./uploads
MAX_FILE_SIZE=100MB

# Exports
EXPORT_DIR=./exports
EOF
        log_success "Fichier .env créé"
    else
        log_info "Fichier .env existant"
    fi
    
    # Créer les répertoires nécessaires
    mkdir -p uploads exports logs data
    log_success "Répertoires créés"
}

# Initialiser la base de données
initialize_database() {
    log_info "Initialisation de la base de données..."
    
    # Créer les tables
    python3 -c "
from src.database.database_manager import create_tables
create_tables()
print('Tables créées')
"
    
    # Peupler avec des données de test
    python3 -c "
from src.database.seed_data import seed_database
seed_database()
print('Données de test ajoutées')
"
    
    log_success "Base de données initialisée"
}

# Construire le frontend
build_frontend() {
    log_info "Construction du frontend..."
    
    if [ -d "$FRONTEND_DIR" ]; then
        cd "$FRONTEND_DIR"
        npm run build
        cd "$PROJECT_DIR"
        log_success "Frontend construit"
    else
        log_warning "Répertoire frontend non trouvé"
    fi
}

# Vérifier l'installation
verify_installation() {
    log_info "Vérification de l'installation..."
    
    # Vérifier Python
    if python3 -c "import fastapi, sqlalchemy, pandas, numpy, scikit-learn" 2>/dev/null; then
        log_success "Dépendances Python principales vérifiées"
    else
        log_warning "Certaines dépendances Python manquantes"
    fi
    
    # Vérifier Node.js
    if [ -d "$FRONTEND_DIR" ] && [ -d "$FRONTEND_DIR/node_modules" ]; then
        log_success "Dépendances Node.js vérifiées"
    else
        log_warning "Dépendances Node.js non installées"
    fi
    
    # Vérifier les fichiers de configuration
    if [ -f ".env" ] && [ -f "requirements.txt" ]; then
        log_success "Fichiers de configuration vérifiés"
    else
        log_warning "Fichiers de configuration manquants"
    fi
}

# Afficher les instructions de démarrage
show_startup_instructions() {
    log_info "=== INSTRUCTIONS DE DÉMARRAGE ==="
    echo ""
    echo "Pour démarrer l'application:"
    echo ""
    echo "1. Activer l'environnement virtuel:"
    echo "   source venv/bin/activate"
    echo ""
    echo "2. Démarrer le backend:"
    echo "   python backend/main.py"
    echo "   ou"
    echo "   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"
    echo ""
    echo "3. Démarrer le frontend (dans un autre terminal):"
    echo "   cd frontend"
    echo "   npm start"
    echo ""
    echo "4. Accéder à l'application:"
    echo "   Frontend: http://localhost:3000"
    echo "   API: http://localhost:8000"
    echo "   Documentation API: http://localhost:8000/docs"
    echo ""
    echo "Pour utiliser Docker:"
    echo "   docker-compose up -d"
    echo ""
    log_success "Configuration terminée!"
}

# Fonction principale
main() {
    log_info "Démarrage de la configuration Geo-LLM (mode simplifié)"
    log_info "Environnement: $ENVIRONMENT"
    
    check_system_requirements
    create_python_venv
    activate_venv
    install_python_dependencies
    install_node_dependencies
    configure_environment
    initialize_database
    build_frontend
    verify_installation
    show_startup_instructions
}

# Exécuter la fonction principale
main "$@"
