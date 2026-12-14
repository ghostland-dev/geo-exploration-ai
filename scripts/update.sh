#!/bin/bash

# Script de mise à jour pour l'application Geo-LLM
# Usage: ./scripts/update.sh [options]

set -e

# Configuration par défaut
BACKUP_BEFORE_UPDATE=true
RESTART_SERVICES=true
UPDATE_DEPENDENCIES=true
UPDATE_DOCKER_IMAGES=true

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
    if ! command -v docker > /dev/null 2>&1; then
        log_error "Docker n'est pas installé"
        exit 1
    fi
    
    # Vérifier Docker Compose
    if ! command -v docker-compose > /dev/null 2>&1; then
        log_error "Docker Compose n'est pas installé"
        exit 1
    fi
    
    # Vérifier Git
    if ! command -v git > /dev/null 2>&1; then
        log_error "Git n'est pas installé"
        exit 1
    fi
    
    # Vérifier Node.js
    if ! command -v node > /dev/null 2>&1; then
        log_error "Node.js n'est pas installé"
        exit 1
    fi
    
    # Vérifier Python
    if ! command -v python3 > /dev/null 2>&1; then
        log_error "Python 3 n'est pas installé"
        exit 1
    fi
    
    log_success "Tous les prérequis sont satisfaits"
}

# Créer une sauvegarde avant la mise à jour
backup_before_update() {
    if [ "$BACKUP_BEFORE_UPDATE" = true ]; then
        log_info "Création d'une sauvegarde avant la mise à jour..."
        
        if [ -f "./scripts/backup.sh" ]; then
            ./scripts/backup.sh full
            log_success "Sauvegarde créée"
        else
            log_warning "Script de sauvegarde non trouvé, sauvegarde ignorée"
        fi
    fi
}

# Mettre à jour le code source
update_source_code() {
    log_info "Mise à jour du code source..."
    
    # Sauvegarder les modifications locales
    git stash push -m "Sauvegarde avant mise à jour $(date)"
    
    # Récupérer les dernières modifications
    git fetch origin
    
    # Vérifier s'il y a des mises à jour disponibles
    local current_branch=$(git branch --show-current)
    local remote_branch="origin/$current_branch"
    
    if git diff --quiet HEAD "$remote_branch"; then
        log_info "Aucune mise à jour disponible"
        return 0
    fi
    
    # Afficher les modifications
    log_info "Modifications disponibles:"
    git log --oneline HEAD.."$remote_branch"
    
    # Demander confirmation
    read -p "Voulez-vous continuer avec la mise à jour? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        log_info "Mise à jour annulée"
        exit 0
    fi
    
    # Appliquer les modifications
    git pull origin "$current_branch"
    
    log_success "Code source mis à jour"
}

# Mettre à jour les dépendances Python
update_python_dependencies() {
    if [ "$UPDATE_DEPENDENCIES" = true ]; then
        log_info "Mise à jour des dépendances Python..."
        
        # Mettre à jour pip
        pip install --upgrade pip
        
        # Mettre à jour les dépendances
        pip install -r requirements.txt --upgrade
        
        log_success "Dépendances Python mises à jour"
    fi
}

# Mettre à jour les dépendances Node.js
update_node_dependencies() {
    if [ "$UPDATE_DEPENDENCIES" = true ]; then
        log_info "Mise à jour des dépendances Node.js..."
        
        # Mettre à jour npm
        npm install -g npm@latest
        
        # Mettre à jour les dépendances du frontend
        cd frontend
        npm update
        cd ..
        
        # Mettre à jour les dépendances racines
        npm update
        
        log_success "Dépendances Node.js mises à jour"
    fi
}

# Mettre à jour les images Docker
update_docker_images() {
    if [ "$UPDATE_DOCKER_IMAGES" = true ]; then
        log_info "Mise à jour des images Docker..."
        
        # Arrêter les services
        docker-compose down
        
        # Supprimer les anciennes images
        docker-compose pull
        
        # Reconstruire les images
        docker-compose build --no-cache
        
        log_success "Images Docker mises à jour"
    fi
}

# Mettre à jour la base de données
update_database() {
    log_info "Mise à jour de la base de données..."
    
    # Démarrer les services
    docker-compose up -d postgres
    
    # Attendre que la base de données soit prête
    sleep 10
    
    # Exécuter les migrations
    if [ -f "./src/database/migrations.py" ]; then
        python3 -c "from src.database.migrations import upgrade_database; upgrade_database()"
        log_success "Base de données mise à jour"
    else
        log_warning "Script de migration non trouvé, migration ignorée"
    fi
}

# Redémarrer les services
restart_services() {
    if [ "$RESTART_SERVICES" = true ]; then
        log_info "Redémarrage des services..."
        
        # Arrêter tous les services
        docker-compose down
        
        # Démarrer les services
        docker-compose up -d
        
        # Attendre que les services soient prêts
        sleep 30
        
        # Vérifier l'état des services
        if docker-compose ps | grep -q "Up"; then
            log_success "Services redémarrés avec succès"
        else
            log_error "Échec du redémarrage des services"
            exit 1
        fi
    fi
}

# Vérifier la santé de l'application
check_application_health() {
    log_info "Vérification de la santé de l'application..."
    
    # Attendre que l'API soit prête
    local max_attempts=30
    local attempt=0
    
    while [ $attempt -lt $max_attempts ]; do
        if curl -s http://localhost:8000/health > /dev/null 2>&1; then
            log_success "API accessible"
            break
        fi
        
        attempt=$((attempt + 1))
        log_info "Tentative $attempt/$max_attempts - Attente de l'API..."
        sleep 10
    done
    
    if [ $attempt -eq $max_attempts ]; then
        log_error "API non accessible après $max_attempts tentatives"
        return 1
    fi
    
    # Vérifier le frontend
    if curl -s http://localhost:3000 > /dev/null 2>&1; then
        log_success "Frontend accessible"
    else
        log_warning "Frontend non accessible"
    fi
    
    # Vérifier la base de données
    if docker-compose exec -T postgres pg_isready -U geo_user -d geo_llm > /dev/null 2>&1; then
        log_success "Base de données accessible"
    else
        log_error "Base de données non accessible"
        return 1
    fi
}

# Nettoyer les ressources inutilisées
cleanup_resources() {
    log_info "Nettoyage des ressources inutilisées..."
    
    # Supprimer les images Docker inutilisées
    docker image prune -f
    
    # Supprimer les conteneurs arrêtés
    docker container prune -f
    
    # Supprimer les volumes inutilisés
    docker volume prune -f
    
    # Supprimer les réseaux inutilisés
    docker network prune -f
    
    log_success "Ressources nettoyées"
}

# Afficher le résumé de la mise à jour
show_update_summary() {
    log_info "=== RÉSUMÉ DE LA MISE À JOUR ==="
    
    echo "Date: $(date)"
    echo "Version Git: $(git rev-parse --short HEAD)"
    echo "Branche: $(git branch --show-current)"
    echo ""
    
    echo "Services:"
    docker-compose ps
    echo ""
    
    echo "Images Docker:"
    docker images | grep geo-llm
    echo ""
    
    echo "Espace disque utilisé:"
    df -h / | tail -1
    echo ""
    
    echo "Mémoire utilisée:"
    free -h | grep Mem
    echo ""
    
    log_success "Mise à jour terminée avec succès!"
}

# Rollback en cas d'échec
rollback() {
    log_error "Échec de la mise à jour, rollback en cours..."
    
    # Restaurer le code source
    git reset --hard HEAD~1
    
    # Restaurer les services
    docker-compose down
    docker-compose up -d
    
    log_warning "Rollback effectué"
}

# Afficher l'aide
show_help() {
    echo "Usage: $0 [options]"
    echo ""
    echo "Options:"
    echo "  --no-backup        Ne pas créer de sauvegarde avant la mise à jour"
    echo "  --no-restart       Ne pas redémarrer les services"
    echo "  --no-dependencies  Ne pas mettre à jour les dépendances"
    echo "  --no-docker        Ne pas mettre à jour les images Docker"
    echo "  --cleanup          Nettoyer les ressources inutilisées"
    echo "  --help             Afficher cette aide"
    echo ""
    echo "Exemples:"
    echo "  $0"
    echo "  $0 --no-backup --no-restart"
    echo "  $0 --cleanup"
}

# Fonction principale
main() {
    log_info "Démarrage de la mise à jour Geo-LLM"
    
    # Vérifier les arguments
    CLEANUP=false
    
    for arg in "$@"; do
        case $arg in
            --no-backup)
                BACKUP_BEFORE_UPDATE=false
                ;;
            --no-restart)
                RESTART_SERVICES=false
                ;;
            --no-dependencies)
                UPDATE_DEPENDENCIES=false
                ;;
            --no-docker)
                UPDATE_DOCKER_IMAGES=false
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
    
    # Exécuter la mise à jour
    check_prerequisites
    backup_before_update
    update_source_code
    update_python_dependencies
    update_node_dependencies
    update_docker_images
    update_database
    restart_services
    
    # Vérifier la santé de l'application
    if ! check_application_health; then
        rollback
        exit 1
    fi
    
    # Nettoyer les ressources si demandé
    if [ "$CLEANUP" = true ]; then
        cleanup_resources
    fi
    
    # Afficher le résumé
    show_update_summary
}

# Gérer les erreurs
trap 'log_error "Erreur détectée, rollback en cours..."; rollback; exit 1' ERR

# Exécuter la fonction principale
main "$@"
