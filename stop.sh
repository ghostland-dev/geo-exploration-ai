#!/bin/bash

# Script d'arrêt pour Geo-LLM
# Usage: ./stop.sh

set -e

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

log_info "Arrêt de l'application Geo-LLM..."

# Arrêter les processus uvicorn
log_info "Arrêt du backend..."
pkill -f "uvicorn backend.main:app" || log_warning "Aucun processus backend trouvé"

# Arrêter les processus npm
log_info "Arrêt du frontend..."
pkill -f "npm start" || log_warning "Aucun processus frontend trouvé"

# Arrêter les processus node liés au frontend
pkill -f "react-scripts start" || log_warning "Aucun processus React trouvé"

# Attendre un peu pour que les processus se terminent
sleep 2

# Vérifier que les ports sont libres
if lsof -i :8001 > /dev/null 2>&1; then
    log_warning "Le port 8001 est encore utilisé"
fi

if lsof -i :3000 > /dev/null 2>&1; then
    log_warning "Le port 3000 est encore utilisé"
fi

log_success "Application Geo-LLM arrêtée"
