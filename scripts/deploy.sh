#!/bin/bash

# Script de déploiement pour l'application Geo-LLM
# Usage: ./scripts/deploy.sh [environment] [options]

set -e

# Configuration par défaut
ENVIRONMENT=${1:-production}
DOCKER_COMPOSE_FILE="docker-compose.yml"
BACKUP_DIR="/backups"
LOG_DIR="/var/log/geo-llm"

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

# Vérifier les prérequis
check_prerequisites() {
    log_info "Vérification des prérequis..."
    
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
    
    # Vérifier les permissions
    if ! docker info &> /dev/null; then
        log_error "Permissions Docker insuffisantes"
        exit 1
    fi
    
    log_success "Prérequis vérifiés"
}

# Créer les répertoires nécessaires
create_directories() {
    log_info "Création des répertoires nécessaires..."
    
    sudo mkdir -p $BACKUP_DIR
    sudo mkdir -p $LOG_DIR
    sudo mkdir -p /var/lib/geo-llm/data
    sudo mkdir -p /var/lib/geo-llm/uploads
    sudo mkdir -p /var/lib/geo-llm/exports
    
    # Définir les permissions
    sudo chown -R 1000:1000 $BACKUP_DIR
    sudo chown -R 1000:1000 $LOG_DIR
    sudo chown -R 1000:1000 /var/lib/geo-llm
    
    log_success "Répertoires créés"
}

# Sauvegarder la base de données
backup_database() {
    log_info "Sauvegarde de la base de données..."
    
    BACKUP_FILE="$BACKUP_DIR/geo-llm-backup-$(date +%Y%m%d-%H%M%S).sql"
    
    # Créer la sauvegarde
    docker-compose exec -T postgres pg_dump -U geo_user geo_llm > $BACKUP_FILE
    
    if [ $? -eq 0 ]; then
        log_success "Sauvegarde créée: $BACKUP_FILE"
    else
        log_error "Échec de la sauvegarde"
        exit 1
    fi
}

# Arrêter les services
stop_services() {
    log_info "Arrêt des services..."
    
    docker-compose down
    
    log_success "Services arrêtés"
}

# Construire les images
build_images() {
    log_info "Construction des images Docker..."
    
    # Construire l'image backend
    docker build -t geo-llm-backend:latest -f Dockerfile .
    
    # Construire l'image frontend
    docker build -t geo-llm-frontend:latest -f Dockerfile.frontend .
    
    log_success "Images construites"
}

# Démarrer les services
start_services() {
    log_info "Démarrage des services..."
    
    # Démarrer les services
    docker-compose up -d
    
    # Attendre que les services soient prêts
    log_info "Attente du démarrage des services..."
    sleep 30
    
    # Vérifier le statut des services
    if docker-compose ps | grep -q "Up"; then
        log_success "Services démarrés"
    else
        log_error "Échec du démarrage des services"
        exit 1
    fi
}

# Exécuter les migrations
run_migrations() {
    log_info "Exécution des migrations de base de données..."
    
    # Attendre que la base de données soit prête
    sleep 10
    
    # Exécuter les migrations
    docker-compose exec backend python -m src.database.migrations
    
    log_success "Migrations exécutées"
}

# Initialiser les données de base
init_data() {
    log_info "Initialisation des données de base..."
    
    # Exécuter le script d'initialisation
    docker-compose exec backend python -m src.database.seed_data
    
    log_success "Données initialisées"
}

# Vérifier la santé des services
health_check() {
    log_info "Vérification de la santé des services..."
    
    # Vérifier le backend
    if curl -f http://localhost:8000/api/health &> /dev/null; then
        log_success "Backend en ligne"
    else
        log_error "Backend hors ligne"
        exit 1
    fi
    
    # Vérifier le frontend
    if curl -f http://localhost:3000 &> /dev/null; then
        log_success "Frontend en ligne"
    else
        log_error "Frontend hors ligne"
        exit 1
    fi
    
    log_success "Tous les services sont en ligne"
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
      - targets: ['backend:8000']
    metrics_path: '/api/metrics'
    scrape_interval: 5s

  - job_name: 'geo-llm-frontend'
    static_configs:
      - targets: ['frontend:3000']
    metrics_path: '/metrics'
    scrape_interval: 15s
EOF
    
    # Démarrer Prometheus
    docker run -d \
        --name geo-llm-prometheus \
        --network geo-llm_default \
        -p 9090:9090 \
        -v /var/lib/geo-llm/prometheus.yml:/etc/prometheus/prometheus.yml \
        prom/prometheus:latest
    
    # Démarrer Grafana
    docker run -d \
        --name geo-llm-grafana \
        --network geo-llm_default \
        -p 3001:3000 \
        -e GF_SECURITY_ADMIN_PASSWORD=admin \
        grafana/grafana:latest
    
    log_success "Monitoring configuré"
}

# Configurer les logs
setup_logging() {
    log_info "Configuration des logs..."
    
    # Créer le fichier de configuration des logs
    cat > /var/lib/geo-llm/logging.conf << EOF
[loggers]
keys=root,geo_llm

[handlers]
keys=consoleHandler,fileHandler

[formatters]
keys=simpleFormatter

[logger_root]
level=INFO
handlers=consoleHandler

[logger_geo_llm]
level=DEBUG
handlers=consoleHandler,fileHandler
qualname=geo_llm
propagate=0

[handler_consoleHandler]
class=StreamHandler
level=INFO
formatter=simpleFormatter
args=(sys.stdout,)

[handler_fileHandler]
class=FileHandler
level=DEBUG
formatter=simpleFormatter
args=('$LOG_DIR/geo-llm.log',)

[formatter_simpleFormatter]
format=%(asctime)s - %(name)s - %(levelname)s - %(message)s
datefmt=%Y-%m-%d %H:%M:%S
EOF
    
    log_success "Logs configurés"
}

# Nettoyer les ressources
cleanup() {
    log_info "Nettoyage des ressources..."
    
    # Supprimer les images non utilisées
    docker image prune -f
    
    # Supprimer les volumes non utilisés
    docker volume prune -f
    
    log_success "Nettoyage terminé"
}

# Afficher l'aide
show_help() {
    echo "Usage: $0 [environment] [options]"
    echo ""
    echo "Environnements:"
    echo "  production    Déploiement en production (défaut)"
    echo "  staging       Déploiement en staging"
    echo "  development   Déploiement en développement"
    echo ""
    echo "Options:"
    echo "  --backup      Sauvegarder avant le déploiement"
    echo "  --no-build    Ne pas reconstruire les images"
    echo "  --no-migrate  Ne pas exécuter les migrations"
    echo "  --no-init     Ne pas initialiser les données"
    echo "  --monitoring  Configurer le monitoring"
    echo "  --cleanup     Nettoyer après le déploiement"
    echo "  --help        Afficher cette aide"
    echo ""
    echo "Exemples:"
    echo "  $0 production --backup --monitoring"
    echo "  $0 staging --no-build --no-migrate"
    echo "  $0 development --cleanup"
}

# Fonction principale
main() {
    log_info "Démarrage du déploiement Geo-LLM"
    log_info "Environnement: $ENVIRONMENT"
    
    # Vérifier les arguments
    BACKUP=false
    NO_BUILD=false
    NO_MIGRATE=false
    NO_INIT=false
    MONITORING=false
    CLEANUP=false
    
    for arg in "$@"; do
        case $arg in
            --backup)
                BACKUP=true
                ;;
            --no-build)
                NO_BUILD=true
                ;;
            --no-migrate)
                NO_MIGRATE=true
                ;;
            --no-init)
                NO_INIT=true
                ;;
            --monitoring)
                MONITORING=true
                ;;
            --cleanup)
                CLEANUP=true
                ;;
            --help)
                show_help
                exit 0
                ;;
        esac
    done
    
    # Exécuter les étapes de déploiement
    check_prerequisites
    create_directories
    
    if [ "$BACKUP" = true ]; then
        backup_database
    fi
    
    stop_services
    
    if [ "$NO_BUILD" = false ]; then
        build_images
    fi
    
    start_services
    
    if [ "$NO_MIGRATE" = false ]; then
        run_migrations
    fi
    
    if [ "$NO_INIT" = false ]; then
        init_data
    fi
    
    health_check
    
    if [ "$MONITORING" = true ]; then
        setup_monitoring
    fi
    
    setup_logging
    
    if [ "$CLEANUP" = true ]; then
        cleanup
    fi
    
    log_success "Déploiement terminé avec succès!"
    log_info "Backend: http://localhost:8000"
    log_info "Frontend: http://localhost:3000"
    if [ "$MONITORING" = true ]; then
        log_info "Prometheus: http://localhost:9090"
        log_info "Grafana: http://localhost:3001 (admin/admin)"
    fi
}

# Exécuter la fonction principale
main "$@"
