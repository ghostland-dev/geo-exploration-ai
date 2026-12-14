"""
Données de base pour l'application d'exploration géologique
"""

import os
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any
from sqlalchemy.orm import Session
from src.database.database_manager import db_manager
from src.database.models import (
    User, Project, Dataset, Analysis, Report, Model3D, DrillingLocation,
    UserRole, ProjectStatus, DataType, AnalysisStatus
)

logger = logging.getLogger(__name__)

def create_sample_users(session: Session) -> List[User]:
    """
    Crée des utilisateurs d'exemple
    
    Args:
        session: Session de base de données
        
    Returns:
        Liste des utilisateurs créés
    """
    users_data = [
        {
            "username": "admin",
            "email": "admin@example.com",
            "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeVKz8QZzQzQzQzQz",  # admin123
            "full_name": "Administrateur",
            "role": UserRole.ADMIN,
            "is_active": True
        },
        {
            "username": "geologist1",
            "email": "geologist1@example.com",
            "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeVKz8QZzQzQzQzQz",  # geologist123
            "full_name": "Marie Dubois",
            "role": UserRole.EDITOR,
            "is_active": True
        },
        {
            "username": "geologist2",
            "email": "geologist2@example.com",
            "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeVKz8QZzQzQzQzQz",  # geologist123
            "full_name": "Pierre Martin",
            "role": UserRole.EDITOR,
            "is_active": True
        },
        {
            "username": "viewer1",
            "email": "viewer1@example.com",
            "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeVKz8QZzQzQzQzQz",  # viewer123
            "full_name": "Sophie Bernard",
            "role": UserRole.VIEWER,
            "is_active": True
        }
    ]
    
    users = []
    for user_data in users_data:
        # Vérifier si l'utilisateur existe déjà
        existing_user = session.query(User).filter(User.username == user_data["username"]).first()
        if not existing_user:
            user = User(**user_data)
            session.add(user)
            users.append(user)
        else:
            users.append(existing_user)
    
    session.commit()
    logger.info(f"{len(users)} utilisateurs créés ou récupérés")
    return users

def create_sample_projects(session: Session, users: List[User]) -> List[Project]:
    """
    Crée des projets d'exemple
    
    Args:
        session: Session de base de données
        users: Liste des utilisateurs
        
    Returns:
        Liste des projets créés
    """
    projects_data = [
        {
            "name": "Exploration Pétrolière - Bassin de Paris",
            "description": "Projet d'exploration pétrolière dans le bassin de Paris avec analyse sismique et géophysique",
            "status": ProjectStatus.ACTIVE,
            "created_by": "admin",
            "location": "Bassin de Paris, France",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 500.0,
            "depth_m": 3000.0
        },
        {
            "name": "Exploration Minérale - Massif Central",
            "description": "Projet d'exploration minérale dans le Massif Central avec analyse satellitaire et géophysique",
            "status": ProjectStatus.ACTIVE,
            "created_by": "geologist1",
            "location": "Massif Central, France",
            "coordinates": {"lat": 45.7640, "lng": 3.0822},
            "area_km2": 300.0,
            "depth_m": 1000.0
        },
        {
            "name": "Étude Géologique - Alpes",
            "description": "Étude géologique des Alpes avec modélisation 3D et analyse multimodale",
            "status": ProjectStatus.COMPLETED,
            "created_by": "geologist2",
            "location": "Alpes, France",
            "coordinates": {"lat": 45.1885, "lng": 6.5677},
            "area_km2": 200.0,
            "depth_m": 5000.0
        }
    ]
    
    projects = []
    for project_data in projects_data:
        # Vérifier si le projet existe déjà
        existing_project = session.query(Project).filter(Project.name == project_data["name"]).first()
        if not existing_project:
            project = Project(**project_data)
            session.add(project)
            projects.append(project)
        else:
            projects.append(existing_project)
    
    session.commit()
    logger.info(f"{len(projects)} projets créés ou récupérés")
    return projects

def create_sample_datasets(session: Session, projects: List[Project]) -> List[Dataset]:
    """
    Crée des datasets d'exemple
    
    Args:
        session: Session de base de données
        projects: Liste des projets
        
    Returns:
        Liste des datasets créés
    """
    datasets_data = [
        {
            "name": "Données Sismiques - Bassin de Paris",
            "description": "Données sismiques 3D du bassin de Paris",
            "data_type": DataType.SEISMIC,
            "file_path": "/data/seismic/bassin_paris_3d.sgy",
            "file_size": 1024000000,  # 1GB
            "file_format": "SEG-Y",
            "metadata": {
                "acquisition_date": "2023-01-15",
                "survey_type": "3D",
                "frequency": "10-80 Hz",
                "bin_size": "25m x 25m"
            },
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "dimensions": {"width": 1000, "height": 1000, "depth": 1000},
            "resolution": {"x": 25.0, "y": 25.0, "z": 4.0},
            "project_id": 1
        },
        {
            "name": "Données Géophysiques - Massif Central",
            "description": "Données magnétiques et gravimétriques du Massif Central",
            "data_type": DataType.GEOPHYSICAL,
            "file_path": "/data/geophysical/massif_central_mag_grav.csv",
            "file_size": 51200000,  # 50MB
            "file_format": "CSV",
            "metadata": {
                "acquisition_date": "2023-02-20",
                "survey_type": "Aéromagnétique et Gravimétrique",
                "line_spacing": "200m",
                "flight_height": "100m"
            },
            "coordinates": {"lat": 45.7640, "lng": 3.0822},
            "dimensions": {"width": 500, "height": 500, "depth": 1},
            "resolution": {"x": 200.0, "y": 200.0, "z": 1.0},
            "project_id": 2
        },
        {
            "name": "Images Satellitaires - Alpes",
            "description": "Images satellitaires Landsat 8 des Alpes",
            "data_type": DataType.SATELLITE,
            "file_path": "/data/satellite/alpes_landsat8.tif",
            "file_size": 256000000,  # 250MB
            "file_format": "GeoTIFF",
            "metadata": {
                "acquisition_date": "2023-03-10",
                "satellite": "Landsat 8",
                "bands": ["B2", "B3", "B4", "B5", "B6", "B7"],
                "resolution": "30m"
            },
            "coordinates": {"lat": 45.1885, "lng": 6.5677},
            "dimensions": {"width": 2000, "height": 2000, "depth": 6},
            "resolution": {"x": 30.0, "y": 30.0, "z": 1.0},
            "project_id": 3
        },
        {
            "name": "Rapports Géologiques - Bassin de Paris",
            "description": "Rapports géologiques et études du bassin de Paris",
            "data_type": DataType.TEXT,
            "file_path": "/data/text/rapports_bassin_paris.pdf",
            "file_size": 10240000,  # 10MB
            "file_format": "PDF",
            "metadata": {
                "acquisition_date": "2023-01-01",
                "document_type": "Rapport Géologique",
                "language": "Français",
                "pages": 150
            },
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "dimensions": {"width": 1, "height": 1, "depth": 1},
            "resolution": {"x": 1.0, "y": 1.0, "z": 1.0},
            "project_id": 1
        }
    ]
    
    datasets = []
    for dataset_data in datasets_data:
        # Vérifier si le dataset existe déjà
        existing_dataset = session.query(Dataset).filter(Dataset.name == dataset_data["name"]).first()
        if not existing_dataset:
            dataset = Dataset(**dataset_data)
            session.add(dataset)
            datasets.append(dataset)
        else:
            datasets.append(existing_dataset)
    
    session.commit()
    logger.info(f"{len(datasets)} datasets créés ou récupérés")
    return datasets

def create_sample_analyses(session: Session, users: List[User], projects: List[Project], datasets: List[Dataset]) -> List[Analysis]:
    """
    Crée des analyses d'exemple
    
    Args:
        session: Session de base de données
        users: Liste des utilisateurs
        projects: Liste des projets
        datasets: Liste des datasets
        
    Returns:
        Liste des analyses créées
    """
    analyses_data = [
        {
            "name": "Analyse Sismique - Bassin de Paris",
            "description": "Analyse des attributs sismiques du bassin de Paris",
            "analysis_type": "seismic_attributes",
            "status": AnalysisStatus.COMPLETED,
            "parameters": {
                "threshold": 0.5,
                "use_ml": True,
                "attributes": ["envelope", "instantaneous_frequency", "coherence"]
            },
            "results": {
                "faults_detected": 15,
                "channels_detected": 8,
                "reservoirs_detected": 3,
                "confidence": 0.85
            },
            "started_at": datetime.now() - timedelta(hours=2),
            "completed_at": datetime.now() - timedelta(hours=1),
            "user_id": 1,
            "project_id": 1,
            "dataset_id": 1
        },
        {
            "name": "Analyse Géophysique - Massif Central",
            "description": "Analyse magnétique et gravimétrique du Massif Central",
            "analysis_type": "geophysical_analysis",
            "status": AnalysisStatus.PROCESSING,
            "parameters": {
                "magnetic_reduction": True,
                "gravity_correction": True,
                "filter_type": "gaussian"
            },
            "results": None,
            "started_at": datetime.now() - timedelta(minutes=30),
            "completed_at": None,
            "user_id": 2,
            "project_id": 2,
            "dataset_id": 2
        },
        {
            "name": "Analyse Satellitaire - Alpes",
            "description": "Analyse des indices spectraux des Alpes",
            "analysis_type": "satellite_analysis",
            "status": AnalysisStatus.COMPLETED,
            "parameters": {
                "indices": ["NDVI", "NDWI", "Iron Oxide", "Clay Minerals"],
                "clustering_method": "kmeans",
                "n_clusters": 5
            },
            "results": {
                "vegetation_areas": 45.2,
                "water_bodies": 12.8,
                "mineral_deposits": 8.5,
                "clay_areas": 15.3
            },
            "started_at": datetime.now() - timedelta(hours=4),
            "completed_at": datetime.now() - timedelta(hours=3),
            "user_id": 3,
            "project_id": 3,
            "dataset_id": 3
        }
    ]
    
    analyses = []
    for analysis_data in analyses_data:
        # Vérifier si l'analyse existe déjà
        existing_analysis = session.query(Analysis).filter(Analysis.name == analysis_data["name"]).first()
        if not existing_analysis:
            analysis = Analysis(**analysis_data)
            session.add(analysis)
            analyses.append(analysis)
        else:
            analyses.append(existing_analysis)
    
    session.commit()
    logger.info(f"{len(analyses)} analyses créées ou récupérées")
    return analyses

def create_sample_reports(session: Session, users: List[User], projects: List[Project]) -> List[Report]:
    """
    Crée des rapports d'exemple
    
    Args:
        session: Session de base de données
        users: Liste des utilisateurs
        projects: Liste des projets
        
    Returns:
        Liste des rapports créés
    """
    reports_data = [
        {
            "title": "Rapport d'Exploration - Bassin de Paris",
            "description": "Rapport complet d'exploration pétrolière du bassin de Paris",
            "report_type": "exploration_report",
            "content": {
                "summary": "Exploration pétrolière réussie dans le bassin de Paris",
                "findings": [
                    "Détection de 3 réservoirs potentiels",
                    "Identification de 15 failles majeures",
                    "Découverte de 8 chenaux sédimentaires"
                ],
                "recommendations": [
                    "Forer le puits A-1 en priorité",
                    "Effectuer une analyse géochimique",
                    "Planifier une campagne sismique 3D"
                ]
            },
            "file_path": "/reports/bassin_paris_exploration.pdf",
            "file_format": "PDF",
            "user_id": 1,
            "project_id": 1
        },
        {
            "title": "Rapport Géologique - Massif Central",
            "description": "Rapport géologique du Massif Central",
            "report_type": "geological_report",
            "content": {
                "summary": "Analyse géologique du Massif Central",
                "findings": [
                    "Détection de zones minérales prometteuses",
                    "Identification de structures géologiques complexes",
                    "Cartographie des formations géologiques"
                ],
                "recommendations": [
                    "Effectuer des forages d'exploration",
                    "Analyser les échantillons géologiques",
                    "Planifier une campagne géophysique"
                ]
            },
            "file_path": "/reports/massif_central_geology.pdf",
            "file_format": "PDF",
            "user_id": 2,
            "project_id": 2
        }
    ]
    
    reports = []
    for report_data in reports_data:
        # Vérifier si le rapport existe déjà
        existing_report = session.query(Report).filter(Report.title == report_data["title"]).first()
        if not existing_report:
            report = Report(**report_data)
            session.add(report)
            reports.append(report)
        else:
            reports.append(existing_report)
    
    session.commit()
    logger.info(f"{len(reports)} rapports créés ou récupérés")
    return reports

def create_sample_models_3d(session: Session, projects: List[Project]) -> List[Model3D]:
    """
    Crée des modèles 3D d'exemple
    
    Args:
        session: Session de base de données
        projects: Liste des projets
        
    Returns:
        Liste des modèles 3D créés
    """
    models_data = [
        {
            "name": "Modèle 3D - Bassin de Paris",
            "description": "Modèle 3D du sous-sol du bassin de Paris",
            "model_type": "subsurface_model",
            "vertices": {
                "count": 1000000,
                "data": "vertices_data.bin"
            },
            "faces": {
                "count": 500000,
                "data": "faces_data.bin"
            },
            "properties": {
                "velocity": "velocity_data.bin",
                "density": "density_data.bin",
                "porosity": "porosity_data.bin"
            },
            "dimensions": {"width": 1000.0, "height": 1000.0, "depth": 3000.0},
            "resolution": {"x": 25.0, "y": 25.0, "z": 4.0},
            "project_id": 1
        },
        {
            "name": "Modèle 3D - Massif Central",
            "description": "Modèle 3D géologique du Massif Central",
            "model_type": "geological_model",
            "vertices": {
                "count": 500000,
                "data": "vertices_data.bin"
            },
            "faces": {
                "count": 250000,
                "data": "faces_data.bin"
            },
            "properties": {
                "lithology": "lithology_data.bin",
                "age": "age_data.bin",
                "mineralization": "mineralization_data.bin"
            },
            "dimensions": {"width": 500.0, "height": 500.0, "depth": 1000.0},
            "resolution": {"x": 200.0, "y": 200.0, "z": 10.0},
            "project_id": 2
        }
    ]
    
    models = []
    for model_data in models_data:
        # Vérifier si le modèle existe déjà
        existing_model = session.query(Model3D).filter(Model3D.name == model_data["name"]).first()
        if not existing_model:
            model = Model3D(**model_data)
            session.add(model)
            models.append(model)
        else:
            models.append(existing_model)
    
    session.commit()
    logger.info(f"{len(models)} modèles 3D créés ou récupérés")
    return models

def create_sample_drilling_locations(session: Session, projects: List[Project]) -> List[DrillingLocation]:
    """
    Crée des emplacements de forage d'exemple
    
    Args:
        session: Session de base de données
        projects: Liste des projets
        
    Returns:
        Liste des emplacements de forage créés
    """
    locations_data = [
        {
            "name": "Puits A-1",
            "coordinates": {"lat": 48.8566, "lng": 2.3522, "depth": 2500.0},
            "geological_score": 0.85,
            "reservoir_properties": {
                "porosity": 0.25,
                "permeability": 100.0,
                "saturation": 0.75
            },
            "mineral_potential": 0.60,
            "oil_potential": 0.80,
            "drilling_cost": 2500000.0,
            "risk_score": 0.30,
            "risk_factors": ["Faille proche", "Profondeur importante"],
            "project_id": 1
        },
        {
            "name": "Puits B-1",
            "coordinates": {"lat": 48.8600, "lng": 2.3600, "depth": 2000.0},
            "geological_score": 0.75,
            "reservoir_properties": {
                "porosity": 0.20,
                "permeability": 80.0,
                "saturation": 0.65
            },
            "mineral_potential": 0.70,
            "oil_potential": 0.65,
            "drilling_cost": 2000000.0,
            "risk_score": 0.40,
            "risk_factors": ["Zone de fracture", "Réservoir complexe"],
            "project_id": 1
        },
        {
            "name": "Forage C-1",
            "coordinates": {"lat": 45.7640, "lng": 3.0822, "depth": 800.0},
            "geological_score": 0.90,
            "reservoir_properties": {
                "porosity": 0.30,
                "permeability": 120.0,
                "saturation": 0.80
            },
            "mineral_potential": 0.85,
            "oil_potential": 0.40,
            "drilling_cost": 1500000.0,
            "risk_score": 0.20,
            "risk_factors": ["Zone stable", "Réservoir homogène"],
            "project_id": 2
        }
    ]
    
    locations = []
    for location_data in locations_data:
        # Vérifier si l'emplacement existe déjà
        existing_location = session.query(DrillingLocation).filter(DrillingLocation.name == location_data["name"]).first()
        if not existing_location:
            location = DrillingLocation(**location_data)
            session.add(location)
            locations.append(location)
        else:
            locations.append(existing_location)
    
    session.commit()
    logger.info(f"{len(locations)} emplacements de forage créés ou récupérés")
    return locations

def seed_database():
    """
    Remplit la base de données avec des données d'exemple
    """
    try:
        session = db_manager.get_session()
        
        # Créer les données dans l'ordre
        users = create_sample_users(session)
        projects = create_sample_projects(session, users)
        datasets = create_sample_datasets(session, projects)
        analyses = create_sample_analyses(session, users, projects, datasets)
        reports = create_sample_reports(session, users, projects)
        models_3d = create_sample_models_3d(session, projects)
        drilling_locations = create_sample_drilling_locations(session, projects)
        
        session.close()
        
        logger.info("Base de données remplie avec succès avec des données d'exemple")
        return True
        
    except Exception as e:
        logger.error(f"Erreur lors du remplissage de la base de données: {e}")
        return False

if __name__ == "__main__":
    # Remplir la base de données si le script est appelé directement
    seed_database()
