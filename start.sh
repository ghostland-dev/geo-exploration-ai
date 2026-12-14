#!/bin/bash

# Script de démarrage simple pour Geo-LLM
# Usage: ./start.sh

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

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    log_error "Environnement virtuel non trouvé. Exécutez d'abord: ./scripts/setup-minimal.sh"
    exit 1
fi

# Activer l'environnement virtuel
log_info "Activation de l'environnement virtuel..."
source venv/bin/activate

# Vérifier si les dépendances sont installées
if ! python -c "import fastapi, uvicorn" 2>/dev/null; then
    log_error "Dépendances Python manquantes. Exécutez d'abord: ./scripts/setup-minimal.sh"
    exit 1
fi

# Vérifier si les dépendances Node.js sont installées
if [ ! -d "frontend/node_modules" ]; then
    log_error "Dépendances Node.js manquantes. Exécutez d'abord: ./scripts/setup-minimal.sh"
    exit 1
fi

log_info "Démarrage de l'application Geo-LLM..."

# Démarrer le backend en arrière-plan
log_info "Démarrage du backend (port 8001)..."
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8001 > logs/backend.log 2>&1 &
BACKEND_PID=$!

# Attendre que le backend soit prêt
log_info "Attente du démarrage du backend..."
sleep 15

# Vérifier que le backend est en cours d'exécution (plusieurs tentatives)
log_info "Vérification du backend..."
for i in {1..5}; do
    if curl -s http://localhost:8001/health > /dev/null 2>&1; then
        break
    fi
    if [ $i -eq 5 ]; then
        log_error "Échec du démarrage du backend après 5 tentatives"
        kill $BACKEND_PID 2>/dev/null || true
        exit 1
    fi
    log_info "Tentative $i/5 - Attente..."
    sleep 5
done

log_success "Backend démarré avec succès (PID: $BACKEND_PID)"

# Démarrer le frontend en arrière-plan
log_info "Démarrage du frontend (port 3000)..."
cd frontend
npm start > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

# Attendre que le frontend soit prêt
log_info "Attente du démarrage du frontend..."
sleep 10

# Vérifier que le frontend est en cours d'exécution
if ! curl -s http://localhost:3000/ > /dev/null 2>&1; then
    log_warning "Frontend peut ne pas être encore prêt"
fi

log_success "Frontend démarré avec succès (PID: $FRONTEND_PID)"

# Afficher les informations d'accès
echo ""
log_info "=== APPLICATION DÉMARRÉE ==="
echo ""
echo "🌐 Frontend: http://localhost:3000"
echo "🔧 API: http://localhost:8001"
echo "📚 Documentation API: http://localhost:8001/docs"
echo ""
echo "📋 Logs:"
echo "   Backend: logs/backend.log"
echo "   Frontend: logs/frontend.log"
echo ""
echo "🛑 Pour arrêter l'application:"
echo "   kill $BACKEND_PID $FRONTEND_PID"
echo "   ou"
echo "   ./stop.sh"
echo ""

# Créer un script d'arrêt
cat > stop.sh << EOF
#!/bin/bash
echo "Arrêt de l'application Geo-LLM..."
kill $BACKEND_PID $FRONTEND_PID 2>/dev/null || true
echo "Application arrêtée."
EOF
chmod +x stop.sh

log_success "Application Geo-LLM démarrée avec succès !"
