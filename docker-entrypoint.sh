#!/bin/bash
set -e

# Fonction pour attendre qu'un service soit prêt
wait_for_service() {
    local host=$1
    local port=$2
    local service_name=$3
    
    echo "En attente de $service_name sur $host:$port..."
    while ! nc -z $host $port; do
        sleep 1
    done
    echo "$service_name est prêt!"
}

# Fonction pour exécuter les migrations de base de données
run_migrations() {
    echo "Exécution des migrations de base de données..."
    python -c "
import sys
sys.path.append('/app')
from src.database import create_tables
create_tables()
print('Migrations terminées')
"
}

# Fonction pour initialiser les données de base
init_data() {
    echo "Initialisation des données de base..."
    python -c "
import sys
sys.path.append('/app')
from src.database import init_base_data
init_base_data()
print('Données de base initialisées')
"
}

# Fonction pour démarrer l'application
start_app() {
    echo "Démarrage de l'application..."
    
    # Attendre que PostgreSQL soit prêt
    wait_for_service postgres 5432 "PostgreSQL"
    
    # Attendre que Redis soit prêt
    wait_for_service redis 6379 "Redis"
    
    # Exécuter les migrations
    run_migrations
    
    # Initialiser les données de base
    init_data
    
    # Démarrer l'application FastAPI
    echo "Démarrage du serveur FastAPI..."
    exec uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4
}

# Fonction pour démarrer le frontend
start_frontend() {
    echo "Démarrage du frontend React..."
    cd frontend
    exec npm start
}

# Fonction pour exécuter les tests
run_tests() {
    echo "Exécution des tests..."
    python -m pytest tests/ -v --cov=src --cov-report=html
}

# Fonction pour exécuter le linting
run_lint() {
    echo "Exécution du linting..."
    python -m flake8 src/
    python -m black --check src/
    python -m isort --check-only src/
}

# Fonction pour formater le code
format_code() {
    echo "Formatage du code..."
    python -m black src/
    python -m isort src/
}

# Fonction pour créer un utilisateur admin
create_admin() {
    echo "Création d'un utilisateur administrateur..."
    python -c "
import sys
sys.path.append('/app')
from src.auth import create_admin_user
create_admin_user()
print('Utilisateur administrateur créé')
"
}

# Fonction pour sauvegarder la base de données
backup_db() {
    echo "Sauvegarde de la base de données..."
    pg_dump -h postgres -U geo_user -d geo_llm > /app/backups/backup_$(date +%Y%m%d_%H%M%S).sql
    echo "Sauvegarde terminée"
}

# Fonction pour restaurer la base de données
restore_db() {
    local backup_file=$1
    if [ -z "$backup_file" ]; then
        echo "Usage: restore_db <backup_file>"
        exit 1
    fi
    echo "Restauration de la base de données depuis $backup_file..."
    psql -h postgres -U geo_user -d geo_llm < "$backup_file"
    echo "Restauration terminée"
}

# Gestion des arguments
case "$1" in
    start)
        start_app
        ;;
    frontend)
        start_frontend
        ;;
    test)
        run_tests
        ;;
    lint)
        run_lint
        ;;
    format)
        format_code
        ;;
    create-admin)
        create_admin
        ;;
    backup)
        backup_db
        ;;
    restore)
        restore_db "$2"
        ;;
    shell)
        exec /bin/bash
        ;;
    *)
        echo "Usage: $0 {start|frontend|test|lint|format|create-admin|backup|restore|shell}"
        exit 1
        ;;
esac
