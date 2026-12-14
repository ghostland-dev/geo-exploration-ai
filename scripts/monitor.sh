#!/bin/bash

# Script de monitoring pour l'application Geo-LLM
# Usage: ./scripts/monitor.sh [options]

set -e

# Configuration par défaut
MONITOR_INTERVAL=60
LOG_FILE="/var/log/geo-llm/monitor.log"
ALERT_EMAIL="admin@example.com"
ALERT_THRESHOLD_CPU=80
ALERT_THRESHOLD_MEMORY=80
ALERT_THRESHOLD_DISK=90

# Couleurs pour les logs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Fonctions utilitaires
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1" | tee -a "$LOG_FILE"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1" | tee -a "$LOG_FILE"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1" | tee -a "$LOG_FILE"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1" | tee -a "$LOG_FILE"
}

# Vérifier l'état des services Docker
check_docker_services() {
    log_info "Vérification des services Docker..."
    
    # Vérifier si Docker est en cours d'exécution
    if ! docker info > /dev/null 2>&1; then
        log_error "Docker n'est pas en cours d'exécution"
        return 1
    fi
    
    # Vérifier les conteneurs Geo-LLM
    local containers=$(docker-compose ps -q)
    if [ -z "$containers" ]; then
        log_error "Aucun conteneur Geo-LLM en cours d'exécution"
        return 1
    fi
    
    # Vérifier l'état de chaque conteneur
    for container in $containers; do
        local status=$(docker inspect --format='{{.State.Status}}' "$container")
        if [ "$status" != "running" ]; then
            log_error "Conteneur $container n'est pas en cours d'exécution (statut: $status)"
            return 1
        fi
    done
    
    log_success "Tous les services Docker sont en cours d'exécution"
    return 0
}

# Vérifier l'utilisation des ressources système
check_system_resources() {
    log_info "Vérification des ressources système..."
    
    # CPU
    local cpu_usage=$(top -bn1 | grep "Cpu(s)" | awk '{print $2}' | cut -d'%' -f1)
    if (( $(echo "$cpu_usage > $ALERT_THRESHOLD_CPU" | bc -l) )); then
        log_warning "Utilisation CPU élevée: ${cpu_usage}%"
    else
        log_success "Utilisation CPU normale: ${cpu_usage}%"
    fi
    
    # Mémoire
    local memory_usage=$(free | grep Mem | awk '{printf "%.0f", $3/$2 * 100.0}')
    if [ "$memory_usage" -gt "$ALERT_THRESHOLD_MEMORY" ]; then
        log_warning "Utilisation mémoire élevée: ${memory_usage}%"
    else
        log_success "Utilisation mémoire normale: ${memory_usage}%"
    fi
    
    # Disque
    local disk_usage=$(df / | tail -1 | awk '{print $5}' | cut -d'%' -f1)
    if [ "$disk_usage" -gt "$ALERT_THRESHOLD_DISK" ]; then
        log_warning "Utilisation disque élevée: ${disk_usage}%"
    else
        log_success "Utilisation disque normale: ${disk_usage}%"
    fi
}

# Vérifier l'état de la base de données
check_database() {
    log_info "Vérification de la base de données..."
    
    # Vérifier la connexion à la base de données
    if docker-compose exec -T postgres pg_isready -U geo_user -d geo_llm > /dev/null 2>&1; then
        log_success "Base de données accessible"
    else
        log_error "Base de données inaccessible"
        return 1
    fi
    
    # Vérifier l'espace disque de la base de données
    local db_size=$(docker-compose exec -T postgres psql -U geo_user -d geo_llm -t -c "SELECT pg_size_pretty(pg_database_size('geo_llm'));" | tr -d ' ')
    log_info "Taille de la base de données: $db_size"
    
    # Vérifier les connexions actives
    local active_connections=$(docker-compose exec -T postgres psql -U geo_user -d geo_llm -t -c "SELECT count(*) FROM pg_stat_activity WHERE state = 'active';" | tr -d ' ')
    log_info "Connexions actives: $active_connections"
}

# Vérifier l'état de l'API
check_api() {
    log_info "Vérification de l'API..."
    
    # Vérifier l'endpoint de santé
    local health_response=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/health)
    if [ "$health_response" = "200" ]; then
        log_success "API accessible"
    else
        log_error "API inaccessible (code: $health_response)"
        return 1
    fi
    
    # Vérifier les endpoints principaux
    local endpoints=("/api/seismic/health" "/api/geophysical/health" "/api/satellite/health")
    for endpoint in "${endpoints[@]}"; do
        local response=$(curl -s -o /dev/null -w "%{http_code}" "http://localhost:8000$endpoint")
        if [ "$response" = "200" ]; then
            log_success "Endpoint $endpoint accessible"
        else
            log_warning "Endpoint $endpoint inaccessible (code: $response)"
        fi
    done
}

# Vérifier l'état du frontend
check_frontend() {
    log_info "Vérification du frontend..."
    
    # Vérifier l'accessibilité du frontend
    local frontend_response=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:3000)
    if [ "$frontend_response" = "200" ]; then
        log_success "Frontend accessible"
    else
        log_error "Frontend inaccessible (code: $frontend_response)"
        return 1
    fi
}

# Vérifier les logs d'erreur
check_error_logs() {
    log_info "Vérification des logs d'erreur..."
    
    # Vérifier les logs Docker
    local docker_errors=$(docker-compose logs --tail=100 | grep -i error | wc -l)
    if [ "$docker_errors" -gt 0 ]; then
        log_warning "Erreurs détectées dans les logs Docker: $docker_errors"
    else
        log_success "Aucune erreur dans les logs Docker"
    fi
    
    # Vérifier les logs Nginx
    local nginx_errors=$(docker-compose logs nginx --tail=100 | grep -i error | wc -l)
    if [ "$nginx_errors" -gt 0 ]; then
        log_warning "Erreurs détectées dans les logs Nginx: $nginx_errors"
    else
        log_success "Aucune erreur dans les logs Nginx"
    fi
}

# Vérifier l'espace disque des volumes Docker
check_docker_volumes() {
    log_info "Vérification des volumes Docker..."
    
    # Vérifier l'espace utilisé par les volumes
    local volume_usage=$(docker system df -v | grep "Local Volumes" | awk '{print $4}')
    log_info "Espace utilisé par les volumes Docker: $volume_usage"
    
    # Vérifier l'espace libre
    local free_space=$(df / | tail -1 | awk '{print $4}')
    if [ "$free_space" -lt 1000000 ]; then  # Moins de 1GB libre
        log_warning "Espace disque faible: ${free_space}KB libre"
    else
        log_success "Espace disque suffisant: ${free_space}KB libre"
    fi
}

# Vérifier la sécurité
check_security() {
    log_info "Vérification de la sécurité..."
    
    # Vérifier les ports ouverts
    local open_ports=$(netstat -tlnp | grep -E ":(80|443|8000|3000|5432|6379)" | wc -l)
    log_info "Ports ouverts: $open_ports"
    
    # Vérifier les connexions suspectes
    local suspicious_connections=$(netstat -an | grep -E "ESTABLISHED.*:80|ESTABLISHED.*:443" | wc -l)
    if [ "$suspicious_connections" -gt 100 ]; then
        log_warning "Nombre élevé de connexions: $suspicious_connections"
    else
        log_success "Nombre de connexions normal: $suspicious_connections"
    fi
}

# Générer un rapport de monitoring
generate_report() {
    log_info "Génération du rapport de monitoring..."
    
    local report_file="/var/log/geo-llm/monitor-report-$(date +%Y%m%d-%H%M%S).txt"
    
    {
        echo "=== RAPPORT DE MONITORING GEO-LLM ==="
        echo "Date: $(date)"
        echo "Serveur: $(hostname)"
        echo ""
        
        echo "=== SERVICES DOCKER ==="
        docker-compose ps
        echo ""
        
        echo "=== RESSOURCES SYSTÈME ==="
        echo "CPU: $(top -bn1 | grep "Cpu(s)" | awk '{print $2}')"
        echo "Mémoire: $(free -h | grep Mem | awk '{print $3 "/" $2}')"
        echo "Disque: $(df -h / | tail -1 | awk '{print $3 "/" $2 " (" $5 ")"}')"
        echo ""
        
        echo "=== BASE DE DONNÉES ==="
        docker-compose exec -T postgres psql -U geo_user -d geo_llm -c "SELECT version();" 2>/dev/null || echo "Base de données inaccessible"
        echo ""
        
        echo "=== API ==="
        curl -s http://localhost:8000/health || echo "API inaccessible"
        echo ""
        
        echo "=== FRONTEND ==="
        curl -s -I http://localhost:3000 | head -1 || echo "Frontend inaccessible"
        echo ""
        
        echo "=== LOGS D'ERREUR ==="
        docker-compose logs --tail=50 | grep -i error || echo "Aucune erreur récente"
        echo ""
        
    } > "$report_file"
    
    log_success "Rapport généré: $report_file"
}

# Envoyer une alerte par email
send_alert() {
    local subject="$1"
    local message="$2"
    
    if command -v mail > /dev/null 2>&1; then
        echo "$message" | mail -s "$subject" "$ALERT_EMAIL"
        log_info "Alerte envoyée par email"
    else
        log_warning "Commande 'mail' non disponible, alerte non envoyée"
    fi
}

# Monitoring en continu
monitor_continuous() {
    log_info "Démarrage du monitoring en continu (intervalle: ${MONITOR_INTERVAL}s)"
    
    while true; do
        log_info "=== VÉRIFICATION PÉRIODIQUE ==="
        
        # Vérifier les services
        if ! check_docker_services; then
            send_alert "ALERTE GEO-LLM" "Services Docker arrêtés"
        fi
        
        # Vérifier les ressources
        check_system_resources
        
        # Vérifier la base de données
        if ! check_database; then
            send_alert "ALERTE GEO-LLM" "Base de données inaccessible"
        fi
        
        # Vérifier l'API
        if ! check_api; then
            send_alert "ALERTE GEO-LLM" "API inaccessible"
        fi
        
        # Vérifier le frontend
        if ! check_frontend; then
            send_alert "ALERTE GEO-LLM" "Frontend inaccessible"
        fi
        
        # Vérifier les logs d'erreur
        check_error_logs
        
        # Vérifier les volumes Docker
        check_docker_volumes
        
        # Vérifier la sécurité
        check_security
        
        log_info "Vérification terminée, attente de ${MONITOR_INTERVAL}s..."
        sleep "$MONITOR_INTERVAL"
    done
}

# Monitoring ponctuel
monitor_once() {
    log_info "=== VÉRIFICATION PONCTUELLE ==="
    
    check_docker_services
    check_system_resources
    check_database
    check_api
    check_frontend
    check_error_logs
    check_docker_volumes
    check_security
    
    log_success "Vérification ponctuelle terminée"
}

# Afficher l'aide
show_help() {
    echo "Usage: $0 [options]"
    echo ""
    echo "Options:"
    echo "  --continuous    Monitoring en continu"
    echo "  --once          Vérification ponctuelle (défaut)"
    echo "  --report        Générer un rapport"
    echo "  --interval N    Intervalle de monitoring en secondes (défaut: 60)"
    echo "  --help          Afficher cette aide"
    echo ""
    echo "Exemples:"
    echo "  $0 --once"
    echo "  $0 --continuous --interval 30"
    echo "  $0 --report"
}

# Fonction principale
main() {
    # Créer le répertoire de logs
    sudo mkdir -p "$(dirname "$LOG_FILE")"
    sudo chown -R $USER:$USER "$(dirname "$LOG_FILE")"
    
    # Vérifier les arguments
    CONTINUOUS=false
    ONCE=true
    REPORT=false
    
    for arg in "$@"; do
        case $arg in
            --continuous)
                CONTINUOUS=true
                ONCE=false
                ;;
            --once)
                ONCE=true
                CONTINUOUS=false
                ;;
            --report)
                REPORT=true
                ;;
            --interval=*)
                MONITOR_INTERVAL="${arg#*=}"
                ;;
            --help)
                show_help
                exit 0
                ;;
        esac
    done
    
    # Exécuter les actions demandées
    if [ "$REPORT" = true ]; then
        generate_report
    fi
    
    if [ "$ONCE" = true ]; then
        monitor_once
    fi
    
    if [ "$CONTINUOUS" = true ]; then
        monitor_continuous
    fi
}

# Exécuter la fonction principale
main "$@"
