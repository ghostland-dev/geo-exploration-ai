"""
Configuration des tests pour l'application d'exploration géologique
"""

import os
import pytest
import tempfile
from typing import Generator
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.database.database_manager import DatabaseManager
from src.database.models import Base
from backend.main import app

# Configuration des tests
TEST_DATABASE_URL = "sqlite:///./test.db"

@pytest.fixture(scope="session")
def test_engine():
    """
    Moteur de base de données de test
    """
    engine = create_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    return engine

@pytest.fixture(scope="session")
def test_session_factory(test_engine):
    """
    Factory de sessions de test
    """
    return sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

@pytest.fixture(scope="function")
def test_db(test_engine, test_session_factory):
    """
    Base de données de test
    """
    # Créer les tables
    Base.metadata.create_all(bind=test_engine)
    
    # Créer une session
    session = test_session_factory()
    
    try:
        yield session
    finally:
        session.close()
        # Supprimer les tables après chaque test
        Base.metadata.drop_all(bind=test_engine)

@pytest.fixture(scope="function")
def test_client(test_db):
    """
    Client de test FastAPI
    """
    # Remplacer la dépendance de base de données
    def override_get_db():
        try:
            yield test_db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as client:
        yield client
    
    # Restaurer la dépendance originale
    app.dependency_overrides.clear()

@pytest.fixture(scope="function")
def test_user_data():
    """
    Données utilisateur de test
    """
    return {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword123",
        "full_name": "Test User",
        "role": "viewer"
    }

@pytest.fixture(scope="function")
def test_project_data():
    """
    Données projet de test
    """
    return {
        "name": "Test Project",
        "description": "Test project description",
        "status": "active",
        "location": "Test Location",
        "coordinates": {"lat": 48.8566, "lng": 2.3522},
        "area_km2": 100.0,
        "depth_m": 1000.0
    }

@pytest.fixture(scope="function")
def test_dataset_data():
    """
    Données dataset de test
    """
    return {
        "name": "Test Dataset",
        "description": "Test dataset description",
        "data_type": "seismic",
        "file_path": "/test/data/test.sgy",
        "file_size": 1024000,
        "file_format": "SEG-Y",
        "metadata": {"test": "value"},
        "coordinates": {"lat": 48.8566, "lng": 2.3522},
        "dimensions": {"width": 100, "height": 100, "depth": 50},
        "resolution": {"x": 25.0, "y": 25.0, "z": 4.0},
        "project_id": 1
    }

@pytest.fixture(scope="function")
def test_analysis_data():
    """
    Données analyse de test
    """
    return {
        "name": "Test Analysis",
        "description": "Test analysis description",
        "analysis_type": "seismic_attributes",
        "parameters": {"threshold": 0.5, "use_ml": True},
        "project_id": 1,
        "dataset_id": 1
    }

@pytest.fixture(scope="function")
def test_report_data():
    """
    Données rapport de test
    """
    return {
        "title": "Test Report",
        "description": "Test report description",
        "report_type": "exploration_report",
        "content": {"summary": "Test summary", "findings": ["Test finding"]},
        "file_path": "/test/reports/test.pdf",
        "file_format": "PDF",
        "project_id": 1
    }

@pytest.fixture(scope="function")
def test_model_3d_data():
    """
    Données modèle 3D de test
    """
    return {
        "name": "Test 3D Model",
        "description": "Test 3D model description",
        "model_type": "subsurface_model",
        "vertices": {"count": 1000, "data": "test_vertices.bin"},
        "faces": {"count": 500, "data": "test_faces.bin"},
        "properties": {"velocity": "test_velocity.bin"},
        "dimensions": {"width": 100.0, "height": 100.0, "depth": 100.0},
        "resolution": {"x": 10.0, "y": 10.0, "z": 10.0},
        "project_id": 1
    }

@pytest.fixture(scope="function")
def test_drilling_location_data():
    """
    Données emplacement de forage de test
    """
    return {
        "name": "Test Drilling Location",
        "coordinates": {"lat": 48.8566, "lng": 2.3522, "depth": 1000.0},
        "geological_score": 0.75,
        "reservoir_properties": {"porosity": 0.25, "permeability": 100.0},
        "mineral_potential": 0.60,
        "oil_potential": 0.80,
        "drilling_cost": 1000000.0,
        "risk_score": 0.30,
        "risk_factors": ["Test risk factor"],
        "project_id": 1
    }

@pytest.fixture(scope="function")
def test_file_data():
    """
    Données de fichier de test
    """
    return {
        "filename": "test_data.sgy",
        "content": b"Test SEG-Y data content",
        "content_type": "application/octet-stream"
    }

@pytest.fixture(scope="function")
def test_geological_data():
    """
    Données géologiques de test
    """
    return {
        "seismic_data": {
            "traces": 1000,
            "samples_per_trace": 1000,
            "sample_rate": 0.004,
            "data": "seismic_data.bin"
        },
        "geophysical_data": {
            "magnetic": "magnetic_data.csv",
            "gravity": "gravity_data.csv",
            "coordinates": "coordinates.csv"
        },
        "satellite_data": {
            "image_path": "satellite_image.tif",
            "bands": ["B2", "B3", "B4", "B5", "B6", "B7"],
            "resolution": 30.0
        },
        "text_data": {
            "documents": ["doc1.pdf", "doc2.pdf"],
            "language": "French",
            "format": "PDF"
        }
    }

@pytest.fixture(scope="function")
def test_analysis_results():
    """
    Résultats d'analyse de test
    """
    return {
        "seismic_analysis": {
            "faults_detected": 10,
            "channels_detected": 5,
            "reservoirs_detected": 2,
            "confidence": 0.85
        },
        "geophysical_analysis": {
            "anomalies_detected": 8,
            "structures_identified": 12,
            "confidence": 0.78
        },
        "satellite_analysis": {
            "vegetation_areas": 45.2,
            "water_bodies": 12.8,
            "mineral_deposits": 8.5,
            "clay_areas": 15.3
        },
        "text_analysis": {
            "entities_extracted": 150,
            "concepts_identified": 75,
            "document_classification": "geological_report"
        }
    }

@pytest.fixture(scope="function")
def test_3d_model_data():
    """
    Données de modèle 3D de test
    """
    return {
        "vertices": [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]],
        "faces": [[0, 1, 2], [0, 2, 3]],
        "properties": {
            "velocity": [2000, 2500, 3000, 3500],
            "density": [2.0, 2.5, 3.0, 3.5]
        },
        "dimensions": {"width": 100.0, "height": 100.0, "depth": 100.0},
        "resolution": {"x": 10.0, "y": 10.0, "z": 10.0}
    }

@pytest.fixture(scope="function")
def test_drilling_optimization_data():
    """
    Données d'optimisation de forage de test
    """
    return {
        "locations": [
            {"lat": 48.8566, "lng": 2.3522, "depth": 1000.0},
            {"lat": 48.8600, "lng": 2.3600, "depth": 1200.0},
            {"lat": 48.8500, "lng": 2.3400, "depth": 800.0}
        ],
        "constraints": {
            "max_cost": 5000000.0,
            "max_risk": 0.5,
            "min_score": 0.6
        },
        "weights": {
            "geological_score": 0.4,
            "cost": 0.3,
            "risk": 0.3
        }
    }

@pytest.fixture(scope="function")
def test_export_data():
    """
    Données d'export de test
    """
    return {
        "format": "PDF",
        "quality": "high",
        "include_metadata": True,
        "page_size": "A4",
        "orientation": "portrait"
    }

@pytest.fixture(scope="function")
def test_visualization_data():
    """
    Données de visualisation de test
    """
    return {
        "chart_type": "line",
        "data": [
            {"x": 0, "y": 10},
            {"x": 1, "y": 15},
            {"x": 2, "y": 12},
            {"x": 3, "y": 18}
        ],
        "title": "Test Chart",
        "x_label": "X Axis",
        "y_label": "Y Axis"
    }

# Configuration des tests d'intégration
@pytest.fixture(scope="session")
def integration_test_engine():
    """
    Moteur de base de données pour les tests d'intégration
    """
    # Utiliser une base de données PostgreSQL pour les tests d'intégration
    database_url = os.getenv("TEST_DATABASE_URL", "postgresql://test_user:test_password@localhost:5432/test_geo_llm")
    engine = create_engine(database_url, pool_pre_ping=True)
    return engine

@pytest.fixture(scope="function")
def integration_test_db(integration_test_engine):
    """
    Base de données de test d'intégration
    """
    # Créer les tables
    Base.metadata.create_all(bind=integration_test_engine)
    
    # Créer une session
    session = sessionmaker(autocommit=False, autoflush=False, bind=integration_test_engine)()
    
    try:
        yield session
    finally:
        session.close()
        # Supprimer les tables après chaque test
        Base.metadata.drop_all(bind=integration_test_engine)

# Configuration des tests de performance
@pytest.fixture(scope="function")
def performance_test_data():
    """
    Données de test de performance
    """
    return {
        "large_dataset_size": 1000000,  # 1 million d'enregistrements
        "large_file_size": 100 * 1024 * 1024,  # 100 MB
        "concurrent_users": 100,
        "request_timeout": 30.0
    }

# Configuration des tests de sécurité
@pytest.fixture(scope="function")
def security_test_data():
    """
    Données de test de sécurité
    """
    return {
        "malicious_inputs": [
            "<script>alert('XSS')</script>",
            "'; DROP TABLE users; --",
            "../../../etc/passwd",
            "{{7*7}}"
        ],
        "invalid_tokens": [
            "invalid_token",
            "expired_token",
            "malformed_token"
        ],
        "unauthorized_actions": [
            "admin_only_action",
            "delete_all_data",
            "access_other_user_data"
        ]
    }
