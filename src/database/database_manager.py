"""
Gestionnaire de base de données pour l'application d'exploration géologique
"""

import os
import logging
from typing import Optional, Dict, Any, List
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, DateTime, Text, Float, Boolean, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
import psycopg2
from psycopg2.extras import RealDictCursor

logger = logging.getLogger(__name__)

Base = declarative_base()

class DatabaseManager:
    """
    Gestionnaire de base de données pour l'application
    """
    
    def __init__(self, database_url: Optional[str] = None):
        """
        Initialise le gestionnaire de base de données
        
        Args:
            database_url: URL de connexion à la base de données
        """
        self.database_url = database_url or os.getenv(
            "DATABASE_URL", 
            "postgresql://geo_user:geo_password@localhost:5432/geo_llm"
        )
        self.engine = None
        self.SessionLocal = None
        self._initialize_connection()
    
    def _initialize_connection(self):
        """
        Initialise la connexion à la base de données
        """
        try:
            self.engine = create_engine(
                self.database_url,
                pool_pre_ping=True,
                pool_recycle=300,
                echo=False
            )
            
            self.SessionLocal = sessionmaker(
                autocommit=False,
                autoflush=False,
                bind=self.engine
            )
            
            logger.info("Connexion à la base de données initialisée")
            
        except Exception as e:
            logger.error(f"Erreur lors de l'initialisation de la base de données: {e}")
            raise
    
    def get_session(self) -> Session:
        """
        Récupère une session de base de données
        
        Returns:
            Session SQLAlchemy
        """
        return self.SessionLocal()
    
    def create_tables(self):
        """
        Crée toutes les tables de la base de données
        """
        try:
            Base.metadata.create_all(bind=self.engine)
            logger.info("Tables de base de données créées")
        except Exception as e:
            logger.error(f"Erreur lors de la création des tables: {e}")
            raise
    
    def drop_tables(self):
        """
        Supprime toutes les tables de la base de données
        """
        try:
            Base.metadata.drop_all(bind=self.engine)
            logger.info("Tables de base de données supprimées")
        except Exception as e:
            logger.error(f"Erreur lors de la suppression des tables: {e}")
            raise
    
    def init_base_data(self):
        """
        Initialise les données de base
        """
        try:
            session = self.get_session()
            
            # Créer un utilisateur administrateur par défaut
            admin_user = User(
                username="admin",
                email="admin@example.com",
                hashed_password="$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeVKz8QZzQzQzQzQz",  # admin123
                role="admin",
                is_active=True
            )
            
            # Vérifier si l'utilisateur existe déjà
            existing_user = session.query(User).filter(User.username == "admin").first()
            if not existing_user:
                session.add(admin_user)
                session.commit()
                logger.info("Utilisateur administrateur créé")
            
            # Créer un projet par défaut
            default_project = Project(
                name="Projet d'exploration par défaut",
                description="Projet d'exploration géologique initial",
                status="active",
                created_by="admin"
            )
            
            existing_project = session.query(Project).filter(Project.name == "Projet d'exploration par défaut").first()
            if not existing_project:
                session.add(default_project)
                session.commit()
                logger.info("Projet par défaut créé")
            
            session.close()
            
        except Exception as e:
            logger.error(f"Erreur lors de l'initialisation des données de base: {e}")
            raise
    
    def test_connection(self) -> bool:
        """
        Teste la connexion à la base de données
        
        Returns:
            True si la connexion est réussie
        """
        try:
            with self.engine.connect() as connection:
                connection.execute("SELECT 1")
            logger.info("Test de connexion à la base de données réussi")
            return True
        except Exception as e:
            logger.error(f"Test de connexion à la base de données échoué: {e}")
            return False
    
    def get_database_info(self) -> Dict[str, Any]:
        """
        Récupère les informations sur la base de données
        
        Returns:
            Dictionnaire avec les informations de la base de données
        """
        try:
            with self.engine.connect() as connection:
                # Informations sur la version PostgreSQL
                version_result = connection.execute("SELECT version()")
                version = version_result.fetchone()[0]
                
                # Informations sur les tables
                tables_result = connection.execute("""
                    SELECT table_name, table_type 
                    FROM information_schema.tables 
                    WHERE table_schema = 'public'
                """)
                tables = [{"name": row[0], "type": row[1]} for row in tables_result]
                
                # Taille de la base de données
                size_result = connection.execute("""
                    SELECT pg_size_pretty(pg_database_size(current_database()))
                """)
                size = size_result.fetchone()[0]
                
                return {
                    "version": version,
                    "tables": tables,
                    "size": size,
                    "connection_status": "connected"
                }
                
        except Exception as e:
            logger.error(f"Erreur lors de la récupération des informations de la base de données: {e}")
            return {
                "version": "Unknown",
                "tables": [],
                "size": "Unknown",
                "connection_status": "error",
                "error": str(e)
            }
    
    def backup_database(self, backup_path: str) -> bool:
        """
        Sauvegarde la base de données
        
        Args:
            backup_path: Chemin de sauvegarde
            
        Returns:
            True si la sauvegarde est réussie
        """
        try:
            import subprocess
            
            # Extraire les informations de connexion de l'URL
            from urllib.parse import urlparse
            parsed_url = urlparse(self.database_url)
            
            # Commande pg_dump
            cmd = [
                "pg_dump",
                "-h", parsed_url.hostname or "localhost",
                "-p", str(parsed_url.port or 5432),
                "-U", parsed_url.username or "geo_user",
                "-d", parsed_url.path[1:] or "geo_llm",
                "-f", backup_path
            ]
            
            # Exécuter la sauvegarde
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                logger.info(f"Sauvegarde de la base de données créée: {backup_path}")
                return True
            else:
                logger.error(f"Erreur lors de la sauvegarde: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Erreur lors de la sauvegarde de la base de données: {e}")
            return False
    
    def restore_database(self, backup_path: str) -> bool:
        """
        Restaure la base de données depuis une sauvegarde
        
        Args:
            backup_path: Chemin de la sauvegarde
            
        Returns:
            True si la restauration est réussie
        """
        try:
            import subprocess
            
            # Extraire les informations de connexion de l'URL
            from urllib.parse import urlparse
            parsed_url = urlparse(self.database_url)
            
            # Commande psql
            cmd = [
                "psql",
                "-h", parsed_url.hostname or "localhost",
                "-p", str(parsed_url.port or 5432),
                "-U", parsed_url.username or "geo_user",
                "-d", parsed_url.path[1:] or "geo_llm",
                "-f", backup_path
            ]
            
            # Exécuter la restauration
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                logger.info(f"Base de données restaurée depuis: {backup_path}")
                return True
            else:
                logger.error(f"Erreur lors de la restauration: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Erreur lors de la restauration de la base de données: {e}")
            return False

# Instance globale du gestionnaire de base de données
db_manager = DatabaseManager()

def get_db() -> Session:
    """
    Dépendance FastAPI pour récupérer une session de base de données
    
    Returns:
        Session SQLAlchemy
    """
    session = db_manager.get_session()
    try:
        yield session
    finally:
        session.close()

def create_tables():
    """
    Fonction utilitaire pour créer les tables
    """
    db_manager.create_tables()

def init_base_data():
    """
    Fonction utilitaire pour initialiser les données de base
    """
    db_manager.init_base_data()
