"""
Système de migration de base de données pour l'application d'exploration géologique
"""

import os
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional
from sqlalchemy import create_engine, text, MetaData, Table, Column, Integer, String, DateTime, Text, Float, Boolean, JSON, ForeignKey, Index
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import psycopg2
from psycopg2.extras import RealDictCursor

logger = logging.getLogger(__name__)

class MigrationManager:
    """
    Gestionnaire de migrations de base de données
    """
    
    def __init__(self, database_url: str):
        """
        Initialise le gestionnaire de migrations
        
        Args:
            database_url: URL de connexion à la base de données
        """
        self.database_url = database_url
        self.engine = create_engine(database_url, pool_pre_ping=True)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self.migrations_table = "schema_migrations"
        self._create_migrations_table()
    
    def _create_migrations_table(self):
        """
        Crée la table des migrations si elle n'existe pas
        """
        try:
            with self.engine.connect() as connection:
                connection.execute(text(f"""
                    CREATE TABLE IF NOT EXISTS {self.migrations_table} (
                        id SERIAL PRIMARY KEY,
                        version VARCHAR(50) UNIQUE NOT NULL,
                        description TEXT,
                        applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        checksum VARCHAR(64)
                    )
                """))
                connection.commit()
                logger.info("Table des migrations créée")
        except Exception as e:
            logger.error(f"Erreur lors de la création de la table des migrations: {e}")
            raise
    
    def get_applied_migrations(self) -> List[str]:
        """
        Récupère la liste des migrations appliquées
        
        Returns:
            Liste des versions de migrations appliquées
        """
        try:
            with self.engine.connect() as connection:
                result = connection.execute(text(f"SELECT version FROM {self.migrations_table} ORDER BY version"))
                return [row[0] for row in result]
        except Exception as e:
            logger.error(f"Erreur lors de la récupération des migrations appliquées: {e}")
            return []
    
    def is_migration_applied(self, version: str) -> bool:
        """
        Vérifie si une migration est déjà appliquée
        
        Args:
            version: Version de la migration
            
        Returns:
            True si la migration est appliquée
        """
        return version in self.get_applied_migrations()
    
    def apply_migration(self, version: str, description: str, sql: str, checksum: str = None):
        """
        Applique une migration
        
        Args:
            version: Version de la migration
            description: Description de la migration
            sql: SQL de la migration
            checksum: Checksum de la migration
        """
        try:
            with self.engine.connect() as connection:
                # Exécuter la migration
                connection.execute(text(sql))
                
                # Enregistrer la migration
                connection.execute(text(f"""
                    INSERT INTO {self.migrations_table} (version, description, checksum)
                    VALUES (:version, :description, :checksum)
                """), {
                    "version": version,
                    "description": description,
                    "checksum": checksum
                })
                
                connection.commit()
                logger.info(f"Migration {version} appliquée: {description}")
                
        except Exception as e:
            logger.error(f"Erreur lors de l'application de la migration {version}: {e}")
            raise
    
    def rollback_migration(self, version: str, rollback_sql: str):
        """
        Annule une migration
        
        Args:
            version: Version de la migration
            rollback_sql: SQL de rollback
        """
        try:
            with self.engine.connect() as connection:
                # Exécuter le rollback
                connection.execute(text(rollback_sql))
                
                # Supprimer l'enregistrement de migration
                connection.execute(text(f"""
                    DELETE FROM {self.migrations_table} WHERE version = :version
                """), {"version": version})
                
                connection.commit()
                logger.info(f"Migration {version} annulée")
                
        except Exception as e:
            logger.error(f"Erreur lors de l'annulation de la migration {version}: {e}")
            raise
    
    def get_migration_status(self) -> Dict[str, Any]:
        """
        Récupère le statut des migrations
        
        Returns:
            Dictionnaire avec le statut des migrations
        """
        try:
            with self.engine.connect() as connection:
                # Récupérer les migrations appliquées
                applied_result = connection.execute(text(f"""
                    SELECT version, description, applied_at, checksum
                    FROM {self.migrations_table}
                    ORDER BY version
                """))
                applied_migrations = [
                    {
                        "version": row[0],
                        "description": row[1],
                        "applied_at": row[2],
                        "checksum": row[3]
                    }
                    for row in applied_result
                ]
                
                # Récupérer les informations sur la base de données
                db_info_result = connection.execute(text("""
                    SELECT 
                        current_database() as database_name,
                        version() as postgresql_version,
                        pg_size_pretty(pg_database_size(current_database())) as database_size
                """))
                db_info = dict(db_info_result.fetchone())
                
                return {
                    "applied_migrations": applied_migrations,
                    "database_info": db_info,
                    "total_migrations": len(applied_migrations)
                }
                
        except Exception as e:
            logger.error(f"Erreur lors de la récupération du statut des migrations: {e}")
            return {
                "applied_migrations": [],
                "database_info": {},
                "total_migrations": 0,
                "error": str(e)
            }
    
    def create_migration_file(self, version: str, description: str, up_sql: str, down_sql: str = None):
        """
        Crée un fichier de migration
        
        Args:
            version: Version de la migration
            description: Description de la migration
            up_sql: SQL de la migration
            down_sql: SQL de rollback
        """
        try:
            # Créer le répertoire des migrations s'il n'existe pas
            migrations_dir = "migrations"
            os.makedirs(migrations_dir, exist_ok=True)
            
            # Créer le fichier de migration
            filename = f"{version}_{description.replace(' ', '_').lower()}.sql"
            filepath = os.path.join(migrations_dir, filename)
            
            with open(filepath, 'w') as f:
                f.write(f"-- Migration: {version}\n")
                f.write(f"-- Description: {description}\n")
                f.write(f"-- Created: {datetime.now().isoformat()}\n\n")
                
                f.write("-- UP Migration\n")
                f.write("-- ============\n")
                f.write(up_sql)
                f.write("\n\n")
                
                if down_sql:
                    f.write("-- DOWN Migration (Rollback)\n")
                    f.write("-- ========================\n")
                    f.write(down_sql)
                    f.write("\n")
            
            logger.info(f"Fichier de migration créé: {filepath}")
            return filepath
            
        except Exception as e:
            logger.error(f"Erreur lors de la création du fichier de migration: {e}")
            raise
    
    def run_migrations(self, migrations: List[Dict[str, str]]):
        """
        Exécute une liste de migrations
        
        Args:
            migrations: Liste des migrations à exécuter
        """
        try:
            for migration in migrations:
                version = migration["version"]
                description = migration["description"]
                sql = migration["sql"]
                checksum = migration.get("checksum")
                
                if not self.is_migration_applied(version):
                    logger.info(f"Application de la migration {version}: {description}")
                    self.apply_migration(version, description, sql, checksum)
                else:
                    logger.info(f"Migration {version} déjà appliquée")
            
            logger.info("Toutes les migrations ont été appliquées")
            
        except Exception as e:
            logger.error(f"Erreur lors de l'exécution des migrations: {e}")
            raise

# Migrations de base

def get_base_migrations() -> List[Dict[str, str]]:
    """
    Récupère les migrations de base
    
    Returns:
        Liste des migrations de base
    """
    return [
        {
            "version": "001",
            "description": "Create users table",
            "sql": """
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    hashed_password VARCHAR(255) NOT NULL,
                    full_name VARCHAR(100),
                    role VARCHAR(20) DEFAULT 'viewer' NOT NULL,
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP
                );
                
                CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
                CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
            """,
            "checksum": "a1b2c3d4e5f6"
        },
        {
            "version": "002",
            "description": "Create projects table",
            "sql": """
                CREATE TABLE IF NOT EXISTS projects (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    status VARCHAR(20) DEFAULT 'active' NOT NULL,
                    created_by VARCHAR(50) REFERENCES users(username) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    location VARCHAR(200),
                    coordinates JSONB,
                    area_km2 FLOAT,
                    depth_m FLOAT
                );
                
                CREATE INDEX IF NOT EXISTS idx_projects_created_by ON projects(created_by);
                CREATE INDEX IF NOT EXISTS idx_projects_status ON projects(status);
            """,
            "checksum": "b2c3d4e5f6g7"
        },
        {
            "version": "003",
            "description": "Create datasets table",
            "sql": """
                CREATE TABLE IF NOT EXISTS datasets (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    data_type VARCHAR(20) NOT NULL,
                    file_path VARCHAR(500) NOT NULL,
                    file_size INTEGER,
                    file_format VARCHAR(20),
                    metadata JSONB,
                    coordinates JSONB,
                    dimensions JSONB,
                    resolution JSONB,
                    project_id INTEGER REFERENCES projects(id) NOT NULL
                );
                
                CREATE INDEX IF NOT EXISTS idx_datasets_type ON datasets(data_type);
                CREATE INDEX IF NOT EXISTS idx_datasets_project ON datasets(project_id);
            """,
            "checksum": "c3d4e5f6g7h8"
        },
        {
            "version": "004",
            "description": "Create analyses table",
            "sql": """
                CREATE TABLE IF NOT EXISTS analyses (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    analysis_type VARCHAR(50) NOT NULL,
                    status VARCHAR(20) DEFAULT 'pending' NOT NULL,
                    parameters JSONB,
                    results JSONB,
                    error_message TEXT,
                    started_at TIMESTAMP,
                    completed_at TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    user_id INTEGER REFERENCES users(id) NOT NULL,
                    project_id INTEGER REFERENCES projects(id) NOT NULL,
                    dataset_id INTEGER REFERENCES datasets(id)
                );
                
                CREATE INDEX IF NOT EXISTS idx_analyses_status ON analyses(status);
                CREATE INDEX IF NOT EXISTS idx_analyses_type ON analyses(analysis_type);
                CREATE INDEX IF NOT EXISTS idx_analyses_user ON analyses(user_id);
            """,
            "checksum": "d4e5f6g7h8i9"
        },
        {
            "version": "005",
            "description": "Create reports table",
            "sql": """
                CREATE TABLE IF NOT EXISTS reports (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(200) NOT NULL,
                    description TEXT,
                    report_type VARCHAR(50) NOT NULL,
                    content JSONB,
                    file_path VARCHAR(500),
                    file_format VARCHAR(20),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    user_id INTEGER REFERENCES users(id) NOT NULL,
                    project_id INTEGER REFERENCES projects(id) NOT NULL
                );
                
                CREATE INDEX IF NOT EXISTS idx_reports_type ON reports(report_type);
                CREATE INDEX IF NOT EXISTS idx_reports_user ON reports(user_id);
                CREATE INDEX IF NOT EXISTS idx_reports_project ON reports(project_id);
            """,
            "checksum": "e5f6g7h8i9j0"
        },
        {
            "version": "006",
            "description": "Create models_3d table",
            "sql": """
                CREATE TABLE IF NOT EXISTS models_3d (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    model_type VARCHAR(50) NOT NULL,
                    vertices JSONB,
                    faces JSONB,
                    properties JSONB,
                    dimensions JSONB,
                    resolution JSONB,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    project_id INTEGER REFERENCES projects(id) NOT NULL
                );
                
                CREATE INDEX IF NOT EXISTS idx_models_3d_type ON models_3d(model_type);
                CREATE INDEX IF NOT EXISTS idx_models_3d_project ON models_3d(project_id);
            """,
            "checksum": "f6g7h8i9j0k1"
        },
        {
            "version": "007",
            "description": "Create drilling_locations table",
            "sql": """
                CREATE TABLE IF NOT EXISTS drilling_locations (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    coordinates JSONB NOT NULL,
                    geological_score FLOAT,
                    reservoir_properties JSONB,
                    mineral_potential FLOAT,
                    oil_potential FLOAT,
                    drilling_cost FLOAT,
                    risk_score FLOAT,
                    risk_factors JSONB,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    project_id INTEGER REFERENCES projects(id) NOT NULL
                );
                
                CREATE INDEX IF NOT EXISTS idx_drilling_project ON drilling_locations(project_id);
                CREATE INDEX IF NOT EXISTS idx_drilling_score ON drilling_locations(geological_score);
            """,
            "checksum": "g7h8i9j0k1l2"
        },
        {
            "version": "008",
            "description": "Create schema_migrations table",
            "sql": """
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    id SERIAL PRIMARY KEY,
                    version VARCHAR(50) UNIQUE NOT NULL,
                    description TEXT,
                    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    checksum VARCHAR(64)
                );
            """,
            "checksum": "h8i9j0k1l2m3"
        }
    ]

def run_database_migrations(database_url: str):
    """
    Exécute les migrations de base de données
    
    Args:
        database_url: URL de connexion à la base de données
    """
    try:
        migration_manager = MigrationManager(database_url)
        migrations = get_base_migrations()
        migration_manager.run_migrations(migrations)
        logger.info("Migrations de base de données exécutées avec succès")
    except Exception as e:
        logger.error(f"Erreur lors de l'exécution des migrations: {e}")
        raise

if __name__ == "__main__":
    # Exécuter les migrations si le script est appelé directement
    import sys
    
    if len(sys.argv) > 1:
        database_url = sys.argv[1]
    else:
        database_url = os.getenv("DATABASE_URL", "postgresql://geo_user:geo_password@localhost:5432/geo_llm")
    
    run_database_migrations(database_url)
