#!/bin/bash

# Script de sauvegarde pour l'application Geo-LLM
# Usage: ./scripts/backup.sh [type] [options]

set -e

# Configuration par défaut
BACKUP_TYPE=${1:-full}
BACKUP_DIR="/backups"
LOG_DIR="/var/log/geo-llm"
RETENTION_DAYS=30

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

# Créer le répertoire de sauvegarde
create_backup_dir() {
    log_info "Création du répertoire de sauvegarde..."
    
    sudo mkdir -p "$BACKUP_DIR"
    sudo chown -R $USER:$USER "$BACKUP_DIR"
    
    log_success "Répertoire de sauvegarde créé"
}

# Sauvegarder la base de données
backup_database() {
    log_info "Sauvegarde de la base de données..."
    
    BACKUP_FILE="$BACKUP_DIR/database-$(date +%Y%m%d-%H%M%S).sql"
    
    # Créer la sauvegarde
    docker-compose exec -T postgres pg_dump -U geo_user geo_llm > "$BACKUP_FILE"
    
    if [ $? -eq 0 ]; then
        log_success "Base de données sauvegardée: $BACKUP_FILE"
        
        # Compresser la sauvegarde
        gzip "$BACKUP_FILE"
        log_success "Sauvegarde compressée: $BACKUP_FILE.gz"
    else
        log_error "Échec de la sauvegarde de la base de données"
        exit 1
    fi
}

# Sauvegarder les fichiers
backup_files() {
    log_info "Sauvegarde des fichiers..."
    
    BACKUP_FILE="$BACKUP_DIR/files-$(date +%Y%m%d-%H%M%S).tar.gz"
    
    # Créer l'archive des fichiers
    tar -czf "$BACKUP_FILE" \
        /var/lib/geo-llm/uploads \
        /var/lib/geo-llm/exports \
        /var/lib/geo-llm/data \
        /var/log/geo-llm \
        --exclude="*.tmp" \
        --exclude="*.log" \
        --exclude="*.cache"
    
    if [ $? -eq 0 ]; then
        log_success "Fichiers sauvegardés: $BACKUP_FILE"
    else
        log_error "Échec de la sauvegarde des fichiers"
        exit 1
    fi
}

# Sauvegarder les configurations
backup_configs() {
    log_info "Sauvegarde des configurations..."
    
    BACKUP_FILE="$BACKUP_DIR/configs-$(date +%Y%m%d-%H%M%S).tar.gz"
    
    # Créer l'archive des configurations
    tar -czf "$BACKUP_FILE" \
        docker-compose.yml \
        Dockerfile \
        Dockerfile.frontend \
        nginx.conf \
        .env \
        requirements.txt \
        frontend/package.json \
        frontend/package-lock.json \
        scripts/
    
    if [ $? -eq 0 ]; then
        log_success "Configurations sauvegardées: $BACKUP_FILE"
    else
        log_error "Échec de la sauvegarde des configurations"
        exit 1
    fi
}

# Sauvegarder les logs
backup_logs() {
    log_info "Sauvegarde des logs..."
    
    BACKUP_FILE="$BACKUP_DIR/logs-$(date +%Y%m%d-%H%M%S).tar.gz"
    
    # Créer l'archive des logs
    tar -czf "$BACKUP_FILE" \
        /var/log/geo-llm \
        /var/log/docker \
        /var/log/nginx \
        --exclude="*.tmp" \
        --exclude="*.cache"
    
    if [ $? -eq 0 ]; then
        log_success "Logs sauvegardés: $BACKUP_FILE"
    else
        log_error "Échec de la sauvegarde des logs"
        exit 1
    fi
}

# Sauvegarder les volumes Docker
backup_volumes() {
    log_info "Sauvegarde des volumes Docker..."
    
    BACKUP_FILE="$BACKUP_DIR/volumes-$(date +%Y%m%d-%H%M%S).tar.gz"
    
    # Créer l'archive des volumes
    docker run --rm \
        -v geo-llm_postgres_data:/data \
        -v geo-llm_redis_data:/redis \
        -v "$BACKUP_DIR":/backup \
        alpine tar -czf "/backup/volumes-$(date +%Y%m%d-%H%M%S).tar.gz" /data /redis
    
    if [ $? -eq 0 ]; then
        log_success "Volumes Docker sauvegardés: $BACKUP_FILE"
    else
        log_error "Échec de la sauvegarde des volumes Docker"
        exit 1
    fi
}

# Créer une sauvegarde complète
backup_full() {
    log_info "Création d'une sauvegarde complète..."
    
    create_backup_dir
    backup_database
    backup_files
    backup_configs
    backup_logs
    backup_volumes
    
    log_success "Sauvegarde complète terminée"
}

# Créer une sauvegarde incrémentale
backup_incremental() {
    log_info "Création d'une sauvegarde incrémentale..."
    
    create_backup_dir
    backup_database
    backup_files
    
    log_success "Sauvegarde incrémentale terminée"
}

# Créer une sauvegarde de la base de données uniquement
backup_database_only() {
    log_info "Création d'une sauvegarde de la base de données uniquement..."
    
    create_backup_dir
    backup_database
    
    log_success "Sauvegarde de la base de données terminée"
}

# Créer une sauvegarde des fichiers uniquement
backup_files_only() {
    log_info "Création d'une sauvegarde des fichiers uniquement..."
    
    create_backup_dir
    backup_files
    
    log_success "Sauvegarde des fichiers terminée"
}

# Nettoyer les anciennes sauvegardes
cleanup_old_backups() {
    log_info "Nettoyage des anciennes sauvegardes..."
    
    # Supprimer les sauvegardes plus anciennes que la rétention
    find "$BACKUP_DIR" -name "*.sql.gz" -mtime +$RETENTION_DAYS -delete
    find "$BACKUP_DIR" -name "*.tar.gz" -mtime +$RETENTION_DAYS -delete
    
    log_success "Anciennes sauvegardes supprimées"
}

# Vérifier l'intégrité des sauvegardes
verify_backups() {
    log_info "Vérification de l'intégrité des sauvegardes..."
    
    # Vérifier les sauvegardes de base de données
    for file in "$BACKUP_DIR"/*.sql.gz; do
        if [ -f "$file" ]; then
            if gzip -t "$file"; then
                log_success "Sauvegarde valide: $file"
            else
                log_error "Sauvegarde corrompue: $file"
            fi
        fi
    done
    
    # Vérifier les sauvegardes de fichiers
    for file in "$BACKUP_DIR"/*.tar.gz; do
        if [ -f "$file" ]; then
            if tar -tzf "$file" > /dev/null; then
                log_success "Archive valide: $file"
            else
                log_error "Archive corrompue: $file"
            fi
        fi
    done
    
    log_success "Vérification terminée"
}

# Lister les sauvegardes
list_backups() {
    log_info "Liste des sauvegardes disponibles..."
    
    echo "Sauvegardes de base de données:"
    ls -lh "$BACKUP_DIR"/*.sql.gz 2>/dev/null || echo "Aucune sauvegarde de base de données"
    
    echo ""
    echo "Sauvegardes de fichiers:"
    ls -lh "$BACKUP_DIR"/*.tar.gz 2>/dev/null || echo "Aucune sauvegarde de fichiers"
    
    echo ""
    echo "Espace utilisé:"
    du -sh "$BACKUP_DIR"
}

# Restaurer la base de données
restore_database() {
    local backup_file="$1"
    
    if [ -z "$backup_file" ]; then
        log_error "Fichier de sauvegarde non spécifié"
        exit 1
    fi
    
    if [ ! -f "$backup_file" ]; then
        log_error "Fichier de sauvegarde non trouvé: $backup_file"
        exit 1
    fi
    
    log_info "Restauration de la base de données depuis: $backup_file"
    
    # Arrêter les services
    docker-compose down
    
    # Restaurer la base de données
    if [[ "$backup_file" == *.gz ]]; then
        gunzip -c "$backup_file" | docker-compose exec -T postgres psql -U geo_user -d geo_llm
    else
        docker-compose exec -T postgres psql -U geo_user -d geo_llm < "$backup_file"
    fi
    
    # Redémarrer les services
    docker-compose up -d
    
    log_success "Base de données restaurée"
}

# Restaurer les fichiers
restore_files() {
    local backup_file="$1"
    
    if [ -z "$backup_file" ]; then
        log_error "Fichier de sauvegarde non spécifié"
        exit 1
    fi
    
    if [ ! -f "$backup_file" ]; then
        log_error "Fichier de sauvegarde non trouvé: $backup_file"
        exit 1
    fi
    
    log_info "Restauration des fichiers depuis: $backup_file"
    
    # Arrêter les services
    docker-compose down
    
    # Restaurer les fichiers
    tar -xzf "$backup_file" -C /
    
    # Redémarrer les services
    docker-compose up -d
    
    log_success "Fichiers restaurés"
}

# Afficher l'aide
show_help() {
    echo "Usage: $0 [type] [options]"
    echo ""
    echo "Types de sauvegarde:"
    echo "  full          Sauvegarde complète (défaut)"
    echo "  incremental   Sauvegarde incrémentale"
    echo "  database      Sauvegarde de la base de données uniquement"
    echo "  files         Sauvegarde des fichiers uniquement"
    echo ""
    echo "Options:"
    echo "  --cleanup     Nettoyer les anciennes sauvegardes"
    echo "  --verify      Vérifier l'intégrité des sauvegardes"
    echo "  --list        Lister les sauvegardes disponibles"
    echo "  --restore-db  Restaurer la base de données"
    echo "  --restore-files Restaurer les fichiers"
    echo "  --help        Afficher cette aide"
    echo ""
    echo "Exemples:"
    echo "  $0 full --cleanup"
    echo "  $0 database --verify"
    echo "  $0 --list"
    echo "  $0 --restore-db /backups/database-20240101-120000.sql.gz"
    echo "  $0 --restore-files /backups/files-20240101-120000.tar.gz"
}

# Fonction principale
main() {
    log_info "Démarrage de la sauvegarde Geo-LLM"
    log_info "Type: $BACKUP_TYPE"
    
    # Vérifier les arguments
    CLEANUP=false
    VERIFY=false
    LIST=false
    RESTORE_DB=""
    RESTORE_FILES=""
    
    for arg in "$@"; do
        case $arg in
            --cleanup)
                CLEANUP=true
                ;;
            --verify)
                VERIFY=true
                ;;
            --list)
                LIST=true
                ;;
            --restore-db=*)
                RESTORE_DB="${arg#*=}"
                ;;
            --restore-files=*)
                RESTORE_FILES="${arg#*=}"
                ;;
            --help)
                show_help
                exit 0
                ;;
        esac
    done
    
    # Exécuter les actions demandées
    if [ "$LIST" = true ]; then
        list_backups
        exit 0
    fi
    
    if [ -n "$RESTORE_DB" ]; then
        restore_database "$RESTORE_DB"
        exit 0
    fi
    
    if [ -n "$RESTORE_FILES" ]; then
        restore_files "$RESTORE_FILES"
        exit 0
    fi
    
    # Exécuter la sauvegarde selon le type
    case $BACKUP_TYPE in
        full)
            backup_full
            ;;
        incremental)
            backup_incremental
            ;;
        database)
            backup_database_only
            ;;
        files)
            backup_files_only
            ;;
        *)
            log_error "Type de sauvegarde non reconnu: $BACKUP_TYPE"
            show_help
            exit 1
            ;;
    esac
    
    if [ "$CLEANUP" = true ]; then
        cleanup_old_backups
    fi
    
    if [ "$VERIFY" = true ]; then
        verify_backups
    fi
    
    log_success "Sauvegarde terminée avec succès!"
}

# Exécuter la fonction principale
main "$@"
