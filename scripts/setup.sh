#!/bin/bash

# Script de configuration initiale pour l'application Geo-LLM
# Usage: ./scripts/setup.sh [environment]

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
    
    # Vérifier Node.js 18+
    if ! command -v node &> /dev/null; then
        log_error "Node.js 18+ n'est pas installé"
        exit 1
    fi
    
    NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
    if [ "$NODE_VERSION" -lt 18 ]; then
        log_error "Node.js 18+ requis, version actuelle: $NODE_VERSION"
        exit 1
    fi
    
    # Vérifier npm
    if ! command -v npm &> /dev/null; then
        log_error "npm n'est pas installé"
        exit 1
    fi
    
    # Vérifier Docker
    if ! command -v docker &> /dev/null; then
        log_error "Docker n'est pas installé"
        exit 1
    fi
    
    # Vérifier Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        log_error "Docker Compose n'est pas installé"
        exit 1
    fi
    
    log_success "Prérequis système vérifiés"
}

# Installer les dépendances système
install_system_dependencies() {
    log_info "Installation des dépendances système..."
    
    # Mettre à jour les paquets
    sudo apt-get update
    
    # Installer les dépendances Python
    sudo apt-get install -y \
        python3-dev \
        python3-pip \
        python3-venv \
        build-essential \
        libssl-dev \
        libffi-dev \
        libxml2-dev \
        libxslt1-dev \
        libjpeg-dev \
        libpng-dev \
        libfreetype6-dev \
        liblcms2-dev \
        libwebp-dev \
        libharfbuzz-dev \
        libfribidi-dev \
        libxcb1-dev \
        libgeos-dev \
        libproj-dev \
        libgdal-dev \
        libspatialindex-dev \
        libhdf5-dev \
        libnetcdf4-dev \
        libopenblas-dev \
        liblapack-dev \
        libatlas-base-dev \
        gfortran \
        pkg-config
    
    # Installer les dépendances pour PostgreSQL
    sudo apt-get install -y \
        postgresql-client \
        libpq-dev
    
    # Installer les dépendances pour les données géospatiales
    sudo apt-get install -y \
        gdal-bin \
        proj-bin \
        libgeos-dev \
        libproj-dev \
        libgdal-dev
    
    log_success "Dépendances système installées"
}

# Créer l'environnement virtuel Python
create_python_venv() {
    log_info "Création de l'environnement virtuel Python..."
    
    # Supprimer l'environnement existant s'il existe
    if [ -d "$VENV_DIR" ]; then
        log_warning "Suppression de l'environnement virtuel existant"
        rm -rf "$VENV_DIR"
    fi
    
    # Créer un nouvel environnement virtuel
    python3 -m venv "$VENV_DIR"
    
    # Activer l'environnement virtuel
    source "$VENV_DIR/bin/activate"
    
    # Mettre à jour pip
    pip install --upgrade pip setuptools wheel
    
    log_success "Environnement virtuel Python créé"
}

# Installer les dépendances Python
install_python_dependencies() {
    log_info "Installation des dépendances Python..."
    
    # Activer l'environnement virtuel
    source "$VENV_DIR/bin/activate"
    
    # Installer les dépendances
    pip install -r "$REQUIREMENTS_FILE"
    
    # Installer les dépendances de développement
    pip install pytest pytest-cov black flake8 mypy
    
    log_success "Dépendances Python installées"
}

# Installer les dépendances Node.js
install_node_dependencies() {
    log_info "Installation des dépendances Node.js..."
    
    cd "$FRONTEND_DIR"
    
    # Installer les dépendances
    npm install
    
    # Installer les dépendances de développement
    npm install --save-dev @types/react @types/react-dom @types/node
    
    cd "$PROJECT_DIR"
    
    log_success "Dépendances Node.js installées"
}

# Configurer la base de données
setup_database() {
    log_info "Configuration de la base de données..."
    
    # Créer la base de données PostgreSQL
    sudo -u postgres createdb geo_llm || log_warning "Base de données existe déjà"
    
    # Créer l'utilisateur
    sudo -u postgres psql -c "CREATE USER geo_user WITH PASSWORD 'geo_password';" || log_warning "Utilisateur existe déjà"
    
    # Accorder les privilèges
    sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE geo_llm TO geo_user;"
    
    # Configurer les variables d'environnement
    cat > .env << EOF
# Configuration de la base de données
DATABASE_URL=postgresql://geo_user:geo_password@localhost:5432/geo_llm

# Configuration de l'application
ENVIRONMENT=$ENVIRONMENT
DEBUG=true
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here

# Configuration des services
REDIS_URL=redis://localhost:6379
CELERY_BROKER_URL=redis://localhost:6379
CELERY_RESULT_BACKEND=redis://localhost:6379

# Configuration des fichiers
UPLOAD_DIR=/var/lib/geo-llm/uploads
EXPORT_DIR=/var/lib/geo-llm/exports
LOG_DIR=/var/log/geo-llm

# Configuration du monitoring
PROMETHEUS_ENABLED=true
GRAFANA_ENABLED=true
EOF
    
    log_success "Base de données configurée"
}

# Configurer les services
setup_services() {
    log_info "Configuration des services..."
    
    # Créer les répertoires nécessaires
    sudo mkdir -p /var/lib/geo-llm/uploads
    sudo mkdir -p /var/lib/geo-llm/exports
    sudo mkdir -p /var/log/geo-llm
    sudo mkdir -p /var/lib/geo-llm/data
    
    # Définir les permissions
    sudo chown -R $USER:$USER /var/lib/geo-llm
    sudo chown -R $USER:$USER /var/log/geo-llm
    
    # Configurer Redis
    sudo systemctl enable redis-server
    sudo systemctl start redis-server
    
    # Configurer PostgreSQL
    sudo systemctl enable postgresql
    sudo systemctl start postgresql
    
    log_success "Services configurés"
}

# Exécuter les migrations
run_migrations() {
    log_info "Exécution des migrations de base de données..."
    
    # Activer l'environnement virtuel
    source "$VENV_DIR/bin/activate"
    
    # Exécuter les migrations
    python -m src.database.migrations
    
    log_success "Migrations exécutées"
}

# Initialiser les données de base
init_data() {
    log_info "Initialisation des données de base..."
    
    # Activer l'environnement virtuel
    source "$VENV_DIR/bin/activate"
    
    # Exécuter le script d'initialisation
    python -m src.database.seed_data
    
    log_success "Données initialisées"
}

# Construire le frontend
build_frontend() {
    log_info "Construction du frontend..."
    
    cd "$FRONTEND_DIR"
    
    # Construire l'application
    npm run build
    
    cd "$PROJECT_DIR"
    
    log_success "Frontend construit"
}

# Configurer les tests
setup_tests() {
    log_info "Configuration des tests..."
    
    # Activer l'environnement virtuel
    source "$VENV_DIR/bin/activate"
    
    # Exécuter les tests
    python -m pytest tests/ -v --cov=src --cov-report=html
    
    log_success "Tests configurés"
}

# Configurer le monitoring
setup_monitoring() {
    log_info "Configuration du monitoring..."
    
    # Créer le fichier de configuration Prometheus
    cat > /var/lib/geo-llm/prometheus.yml << EOF
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'geo-llm-backend'
    static_configs:
      - targets: ['localhost:8000']
    metrics_path: '/api/metrics'
    scrape_interval: 5s

  - job_name: 'geo-llm-frontend'
    static_configs:
      - targets: ['localhost:3000']
    metrics_path: '/metrics'
    scrape_interval: 15s
EOF
    
    # Créer le fichier de configuration Grafana
    cat > /var/lib/geo-llm/grafana.ini << EOF
[server]
http_port = 3001

[security]
admin_password = admin

[database]
type = sqlite3
path = /var/lib/grafana/grafana.db

[log]
mode = console
level = info
EOF
    
    log_success "Monitoring configuré"
}

# Créer les scripts de démarrage
create_startup_scripts() {
    log_info "Création des scripts de démarrage..."
    
    # Script de démarrage du backend
    cat > scripts/start_backend.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")/.."
source venv/bin/activate
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
EOF
    
    # Script de démarrage du frontend
    cat > scripts/start_frontend.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")/../frontend"
npm start
EOF
    
    # Script de démarrage des services
    cat > scripts/start_services.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")/.."
docker-compose up -d
EOF
    
    # Rendre les scripts exécutables
    chmod +x scripts/start_backend.sh
    chmod +x scripts/start_frontend.sh
    chmod +x scripts/start_services.sh
    
    log_success "Scripts de démarrage créés"
}

# Afficher l'aide
show_help() {
    echo "Usage: $0 [environment]"
    echo ""
    echo "Environnements:"
    echo "  development   Configuration pour le développement (défaut)"
    echo "  staging       Configuration pour le staging"
    echo "  production    Configuration pour la production"
    echo ""
    echo "Exemples:"
    echo "  $0 development"
    echo "  $0 staging"
    echo "  $0 production"
}

# Fonction principale
main() {
    log_info "Démarrage de la configuration Geo-LLM"
    log_info "Environnement: $ENVIRONMENT"
    
    # Vérifier les arguments
    if [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
        show_help
        exit 0
    fi
    
    # Exécuter les étapes de configuration
    check_system_requirements
    install_system_dependencies
    create_python_venv
    install_python_dependencies
    install_node_dependencies
    setup_database
    setup_services
    run_migrations
    init_data
    build_frontend
    setup_tests
    setup_monitoring
    create_startup_scripts
    
    log_success "Configuration terminée avec succès!"
    log_info "Pour démarrer l'application:"
    log_info "  Backend: ./scripts/start_backend.sh"
    log_info "  Frontend: ./scripts/start_frontend.sh"
    log_info "  Services: ./scripts/start_services.sh"
    log_info "  Déploiement: ./scripts/deploy.sh $ENVIRONMENT"
}

# Exécuter la fonction principale
main "$@"
