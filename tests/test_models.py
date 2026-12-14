"""
Tests des modèles
"""

import pytest
from src.database.models import (
    User, Project, Dataset, Analysis, Report, Model3D, DrillingLocation,
    UserRole, ProjectStatus, DataType, AnalysisStatus,
    UserBase, UserCreate, UserUpdate, UserResponse,
    ProjectBase, ProjectCreate, ProjectUpdate, ProjectResponse,
    DatasetBase, DatasetCreate, DatasetUpdate, DatasetResponse,
    AnalysisBase, AnalysisCreate, AnalysisUpdate, AnalysisResponse,
    ReportBase, ReportCreate, ReportUpdate, ReportResponse,
    Model3DBase, Model3DCreate, Model3DUpdate, Model3DResponse,
    DrillingLocationBase, DrillingLocationCreate, DrillingLocationUpdate, DrillingLocationResponse
)

class TestUserModel:
    """Tests pour le modèle utilisateur"""
    
    def test_user_creation(self):
        """Test de création d'utilisateur"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password",
            full_name="Test User",
            role="viewer"
        )
        
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.hashed_password == "hashed_password"
        assert user.full_name == "Test User"
        assert user.role == "viewer"
        assert user.is_active is True
    
    def test_user_defaults(self):
        """Test des valeurs par défaut de l'utilisateur"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        
        assert user.role == "viewer"
        assert user.is_active is True
        assert user.created_at is not None
        assert user.updated_at is not None
        assert user.last_login is None
    
    def test_user_relationships(self):
        """Test des relations de l'utilisateur"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        
        # Vérifier que les relations sont initialisées
        assert user.projects == []
        assert user.analyses == []
        assert user.reports == []

class TestProjectModel:
    """Tests pour le modèle projet"""
    
    def test_project_creation(self):
        """Test de création de projet"""
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser",
            location="Test Location",
            coordinates={"lat": 48.8566, "lng": 2.3522},
            area_km2=100.0,
            depth_m=1000.0
        )
        
        assert project.name == "Test Project"
        assert project.description == "Test project description"
        assert project.status == "active"
        assert project.created_by == "testuser"
        assert project.location == "Test Location"
        assert project.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert project.area_km2 == 100.0
        assert project.depth_m == 1000.0
    
    def test_project_defaults(self):
        """Test des valeurs par défaut du projet"""
        project = Project(
            name="Test Project",
            created_by="testuser"
        )
        
        assert project.status == "active"
        assert project.created_at is not None
        assert project.updated_at is not None
        assert project.location is None
        assert project.coordinates is None
        assert project.area_km2 is None
        assert project.depth_m is None
    
    def test_project_relationships(self):
        """Test des relations du projet"""
        project = Project(
            name="Test Project",
            created_by="testuser"
        )
        
        # Vérifier que les relations sont initialisées
        assert project.owner is None
        assert project.datasets == []
        assert project.analyses == []
        assert project.reports == []

class TestDatasetModel:
    """Tests pour le modèle dataset"""
    
    def test_dataset_creation(self):
        """Test de création de dataset"""
        dataset = Dataset(
            name="Test Dataset",
            description="Test dataset description",
            data_type="seismic",
            file_path="/test/data/test.sgy",
            file_size=1024000,
            file_format="SEG-Y",
            metadata={"test": "value"},
            coordinates={"lat": 48.8566, "lng": 2.3522},
            dimensions={"width": 100, "height": 100, "depth": 50},
            resolution={"x": 25.0, "y": 25.0, "z": 4.0},
            project_id=1
        )
        
        assert dataset.name == "Test Dataset"
        assert dataset.description == "Test dataset description"
        assert dataset.data_type == "seismic"
        assert dataset.file_path == "/test/data/test.sgy"
        assert dataset.file_size == 1024000
        assert dataset.file_format == "SEG-Y"
        assert dataset.metadata == {"test": "value"}
        assert dataset.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert dataset.dimensions == {"width": 100, "height": 100, "depth": 50}
        assert dataset.resolution == {"x": 25.0, "y": 25.0, "z": 4.0}
        assert dataset.project_id == 1
    
    def test_dataset_defaults(self):
        """Test des valeurs par défaut du dataset"""
        dataset = Dataset(
            name="Test Dataset",
            data_type="seismic",
            file_path="/test/data/test.sgy",
            project_id=1
        )
        
        assert dataset.description is None
        assert dataset.file_size is None
        assert dataset.file_format is None
        assert dataset.metadata is None
        assert dataset.coordinates is None
        assert dataset.dimensions is None
        assert dataset.resolution is None
    
    def test_dataset_relationships(self):
        """Test des relations du dataset"""
        dataset = Dataset(
            name="Test Dataset",
            data_type="seismic",
            file_path="/test/data/test.sgy",
            project_id=1
        )
        
        # Vérifier que les relations sont initialisées
        assert dataset.project is None
        assert dataset.analyses == []

class TestAnalysisModel:
    """Tests pour le modèle analyse"""
    
    def test_analysis_creation(self):
        """Test de création d'analyse"""
        analysis = Analysis(
            name="Test Analysis",
            description="Test analysis description",
            analysis_type="seismic_attributes",
            status="pending",
            parameters={"threshold": 0.5, "use_ml": True},
            results={"faults": 10, "channels": 5},
            error_message=None,
            started_at=None,
            completed_at=None,
            user_id=1,
            project_id=1,
            dataset_id=1
        )
        
        assert analysis.name == "Test Analysis"
        assert analysis.description == "Test analysis description"
        assert analysis.analysis_type == "seismic_attributes"
        assert analysis.status == "pending"
        assert analysis.parameters == {"threshold": 0.5, "use_ml": True}
        assert analysis.results == {"faults": 10, "channels": 5}
        assert analysis.error_message is None
        assert analysis.started_at is None
        assert analysis.completed_at is None
        assert analysis.user_id == 1
        assert analysis.project_id == 1
        assert analysis.dataset_id == 1
    
    def test_analysis_defaults(self):
        """Test des valeurs par défaut de l'analyse"""
        analysis = Analysis(
            name="Test Analysis",
            analysis_type="seismic_attributes",
            user_id=1,
            project_id=1
        )
        
        assert analysis.description is None
        assert analysis.status == "pending"
        assert analysis.parameters is None
        assert analysis.results is None
        assert analysis.error_message is None
        assert analysis.started_at is None
        assert analysis.completed_at is None
        assert analysis.created_at is not None
        assert analysis.dataset_id is None
    
    def test_analysis_relationships(self):
        """Test des relations de l'analyse"""
        analysis = Analysis(
            name="Test Analysis",
            analysis_type="seismic_attributes",
            user_id=1,
            project_id=1
        )
        
        # Vérifier que les relations sont initialisées
        assert analysis.user is None
        assert analysis.project is None
        assert analysis.dataset is None

class TestReportModel:
    """Tests pour le modèle rapport"""
    
    def test_report_creation(self):
        """Test de création de rapport"""
        report = Report(
            title="Test Report",
            description="Test report description",
            report_type="exploration_report",
            content={"summary": "Test summary", "findings": ["Test finding"]},
            file_path="/test/reports/test.pdf",
            file_format="PDF",
            user_id=1,
            project_id=1
        )
        
        assert report.title == "Test Report"
        assert report.description == "Test report description"
        assert report.report_type == "exploration_report"
        assert report.content == {"summary": "Test summary", "findings": ["Test finding"]}
        assert report.file_path == "/test/reports/test.pdf"
        assert report.file_format == "PDF"
        assert report.user_id == 1
        assert report.project_id == 1
    
    def test_report_defaults(self):
        """Test des valeurs par défaut du rapport"""
        report = Report(
            title="Test Report",
            report_type="exploration_report",
            user_id=1,
            project_id=1
        )
        
        assert report.description is None
        assert report.content is None
        assert report.file_path is None
        assert report.file_format is None
        assert report.created_at is not None
        assert report.updated_at is not None
    
    def test_report_relationships(self):
        """Test des relations du rapport"""
        report = Report(
            title="Test Report",
            report_type="exploration_report",
            user_id=1,
            project_id=1
        )
        
        # Vérifier que les relations sont initialisées
        assert report.user is None
        assert report.project is None

class TestModel3DModel:
    """Tests pour le modèle 3D"""
    
    def test_model_3d_creation(self):
        """Test de création de modèle 3D"""
        model_3d = Model3D(
            name="Test 3D Model",
            description="Test 3D model description",
            model_type="subsurface_model",
            vertices={"count": 1000, "data": "vertices_data.bin"},
            faces={"count": 500, "data": "faces_data.bin"},
            properties={"velocity": "velocity_data.bin", "density": "density_data.bin"},
            dimensions={"width": 100.0, "height": 100.0, "depth": 100.0},
            resolution={"x": 10.0, "y": 10.0, "z": 10.0},
            project_id=1
        )
        
        assert model_3d.name == "Test 3D Model"
        assert model_3d.description == "Test 3D model description"
        assert model_3d.model_type == "subsurface_model"
        assert model_3d.vertices == {"count": 1000, "data": "vertices_data.bin"}
        assert model_3d.faces == {"count": 500, "data": "faces_data.bin"}
        assert model_3d.properties == {"velocity": "velocity_data.bin", "density": "density_data.bin"}
        assert model_3d.dimensions == {"width": 100.0, "height": 100.0, "depth": 100.0}
        assert model_3d.resolution == {"x": 10.0, "y": 10.0, "z": 10.0}
        assert model_3d.project_id == 1
    
    def test_model_3d_defaults(self):
        """Test des valeurs par défaut du modèle 3D"""
        model_3d = Model3D(
            name="Test 3D Model",
            model_type="subsurface_model",
            project_id=1
        )
        
        assert model_3d.description is None
        assert model_3d.vertices is None
        assert model_3d.faces is None
        assert model_3d.properties is None
        assert model_3d.dimensions is None
        assert model_3d.resolution is None
        assert model_3d.created_at is not None
    
    def test_model_3d_relationships(self):
        """Test des relations du modèle 3D"""
        model_3d = Model3D(
            name="Test 3D Model",
            model_type="subsurface_model",
            project_id=1
        )
        
        # Vérifier que les relations sont initialisées
        assert model_3d.project is None

class TestDrillingLocationModel:
    """Tests pour le modèle emplacement de forage"""
    
    def test_drilling_location_creation(self):
        """Test de création d'emplacement de forage"""
        drilling_location = DrillingLocation(
            name="Test Drilling Location",
            coordinates={"lat": 48.8566, "lng": 2.3522, "depth": 1000.0},
            geological_score=0.75,
            reservoir_properties={"porosity": 0.25, "permeability": 100.0},
            mineral_potential=0.60,
            oil_potential=0.80,
            drilling_cost=1000000.0,
            risk_score=0.30,
            risk_factors=["Test risk factor"],
            project_id=1
        )
        
        assert drilling_location.name == "Test Drilling Location"
        assert drilling_location.coordinates == {"lat": 48.8566, "lng": 2.3522, "depth": 1000.0}
        assert drilling_location.geological_score == 0.75
        assert drilling_location.reservoir_properties == {"porosity": 0.25, "permeability": 100.0}
        assert drilling_location.mineral_potential == 0.60
        assert drilling_location.oil_potential == 0.80
        assert drilling_location.drilling_cost == 1000000.0
        assert drilling_location.risk_score == 0.30
        assert drilling_location.risk_factors == ["Test risk factor"]
        assert drilling_location.project_id == 1
    
    def test_drilling_location_defaults(self):
        """Test des valeurs par défaut de l'emplacement de forage"""
        drilling_location = DrillingLocation(
            name="Test Drilling Location",
            coordinates={"lat": 48.8566, "lng": 2.3522, "depth": 1000.0},
            project_id=1
        )
        
        assert drilling_location.geological_score is None
        assert drilling_location.reservoir_properties is None
        assert drilling_location.mineral_potential is None
        assert drilling_location.oil_potential is None
        assert drilling_location.drilling_cost is None
        assert drilling_location.risk_score is None
        assert drilling_location.risk_factors is None
        assert drilling_location.created_at is not None
    
    def test_drilling_location_relationships(self):
        """Test des relations de l'emplacement de forage"""
        drilling_location = DrillingLocation(
            name="Test Drilling Location",
            coordinates={"lat": 48.8566, "lng": 2.3522, "depth": 1000.0},
            project_id=1
        )
        
        # Vérifier que les relations sont initialisées
        assert drilling_location.project is None

class TestPydanticModels:
    """Tests pour les modèles Pydantic"""
    
    def test_user_base_model(self):
        """Test du modèle de base utilisateur"""
        user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "full_name": "Test User",
            "role": "viewer",
            "is_active": True
        }
        
        user = UserBase(**user_data)
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.full_name == "Test User"
        assert user.role == "viewer"
        assert user.is_active is True
    
    def test_user_create_model(self):
        """Test du modèle de création utilisateur"""
        user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123",
            "full_name": "Test User",
            "role": "viewer",
            "is_active": True
        }
        
        user = UserCreate(**user_data)
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.password == "password123"
        assert user.full_name == "Test User"
        assert user.role == "viewer"
        assert user.is_active is True
    
    def test_user_update_model(self):
        """Test du modèle de mise à jour utilisateur"""
        user_data = {
            "username": "updateduser",
            "email": "updated@example.com",
            "full_name": "Updated User",
            "role": "admin",
            "is_active": False
        }
        
        user = UserUpdate(**user_data)
        assert user.username == "updateduser"
        assert user.email == "updated@example.com"
        assert user.full_name == "Updated User"
        assert user.role == "admin"
        assert user.is_active is False
    
    def test_user_response_model(self):
        """Test du modèle de réponse utilisateur"""
        user_data = {
            "id": 1,
            "username": "testuser",
            "email": "test@example.com",
            "full_name": "Test User",
            "role": "viewer",
            "is_active": True,
            "created_at": "2024-01-01T00:00:00Z",
            "updated_at": "2024-01-01T00:00:00Z",
            "last_login": None
        }
        
        user = UserResponse(**user_data)
        assert user.id == 1
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.full_name == "Test User"
        assert user.role == "viewer"
        assert user.is_active is True
        assert user.created_at == "2024-01-01T00:00:00Z"
        assert user.updated_at == "2024-01-01T00:00:00Z"
        assert user.last_login is None
    
    def test_project_base_model(self):
        """Test du modèle de base projet"""
        project_data = {
            "name": "Test Project",
            "description": "Test project description",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0
        }
        
        project = ProjectBase(**project_data)
        assert project.name == "Test Project"
        assert project.description == "Test project description"
        assert project.status == "active"
        assert project.location == "Test Location"
        assert project.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert project.area_km2 == 100.0
        assert project.depth_m == 1000.0
    
    def test_project_create_model(self):
        """Test du modèle de création projet"""
        project_data = {
            "name": "Test Project",
            "description": "Test project description",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0
        }
        
        project = ProjectCreate(**project_data)
        assert project.name == "Test Project"
        assert project.description == "Test project description"
        assert project.status == "active"
        assert project.location == "Test Location"
        assert project.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert project.area_km2 == 100.0
        assert project.depth_m == 1000.0
    
    def test_project_update_model(self):
        """Test du modèle de mise à jour projet"""
        project_data = {
            "name": "Updated Project",
            "description": "Updated project description",
            "status": "completed",
            "location": "Updated Location",
            "coordinates": {"lat": 49.8566, "lng": 3.3522},
            "area_km2": 200.0,
            "depth_m": 2000.0
        }
        
        project = ProjectUpdate(**project_data)
        assert project.name == "Updated Project"
        assert project.description == "Updated project description"
        assert project.status == "completed"
        assert project.location == "Updated Location"
        assert project.coordinates == {"lat": 49.8566, "lng": 3.3522}
        assert project.area_km2 == 200.0
        assert project.depth_m == 2000.0
    
    def test_project_response_model(self):
        """Test du modèle de réponse projet"""
        project_data = {
            "id": 1,
            "name": "Test Project",
            "description": "Test project description",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0,
            "created_by": "testuser",
            "created_at": "2024-01-01T00:00:00Z",
            "updated_at": "2024-01-01T00:00:00Z"
        }
        
        project = ProjectResponse(**project_data)
        assert project.id == 1
        assert project.name == "Test Project"
        assert project.description == "Test project description"
        assert project.status == "active"
        assert project.location == "Test Location"
        assert project.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert project.area_km2 == 100.0
        assert project.depth_m == 1000.0
        assert project.created_by == "testuser"
        assert project.created_at == "2024-01-01T00:00:00Z"
        assert project.updated_at == "2024-01-01T00:00:00Z"
    
    def test_dataset_base_model(self):
        """Test du modèle de base dataset"""
        dataset_data = {
            "name": "Test Dataset",
            "description": "Test dataset description",
            "data_type": "seismic",
            "file_path": "/test/data/test.sgy",
            "file_size": 1024000,
            "file_format": "SEG-Y",
            "metadata": {"test": "value"},
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "dimensions": {"width": 100, "height": 100, "depth": 50},
            "resolution": {"x": 25.0, "y": 25.0, "z": 4.0}
        }
        
        dataset = DatasetBase(**dataset_data)
        assert dataset.name == "Test Dataset"
        assert dataset.description == "Test dataset description"
        assert dataset.data_type == "seismic"
        assert dataset.file_path == "/test/data/test.sgy"
        assert dataset.file_size == 1024000
        assert dataset.file_format == "SEG-Y"
        assert dataset.metadata == {"test": "value"}
        assert dataset.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert dataset.dimensions == {"width": 100, "height": 100, "depth": 50}
        assert dataset.resolution == {"x": 25.0, "y": 25.0, "z": 4.0}
    
    def test_dataset_create_model(self):
        """Test du modèle de création dataset"""
        dataset_data = {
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
        
        dataset = DatasetCreate(**dataset_data)
        assert dataset.name == "Test Dataset"
        assert dataset.description == "Test dataset description"
        assert dataset.data_type == "seismic"
        assert dataset.file_path == "/test/data/test.sgy"
        assert dataset.file_size == 1024000
        assert dataset.file_format == "SEG-Y"
        assert dataset.metadata == {"test": "value"}
        assert dataset.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert dataset.dimensions == {"width": 100, "height": 100, "depth": 50}
        assert dataset.resolution == {"x": 25.0, "y": 25.0, "z": 4.0}
        assert dataset.project_id == 1
    
    def test_dataset_update_model(self):
        """Test du modèle de mise à jour dataset"""
        dataset_data = {
            "name": "Updated Dataset",
            "description": "Updated dataset description",
            "metadata": {"updated": "value"},
            "coordinates": {"lat": 49.8566, "lng": 3.3522},
            "dimensions": {"width": 200, "height": 200, "depth": 100},
            "resolution": {"x": 12.5, "y": 12.5, "z": 2.0}
        }
        
        dataset = DatasetUpdate(**dataset_data)
        assert dataset.name == "Updated Dataset"
        assert dataset.description == "Updated dataset description"
        assert dataset.metadata == {"updated": "value"}
        assert dataset.coordinates == {"lat": 49.8566, "lng": 3.3522}
        assert dataset.dimensions == {"width": 200, "height": 200, "depth": 100}
        assert dataset.resolution == {"x": 12.5, "y": 12.5, "z": 2.0}
    
    def test_dataset_response_model(self):
        """Test du modèle de réponse dataset"""
        dataset_data = {
            "id": 1,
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
        
        dataset = DatasetResponse(**dataset_data)
        assert dataset.id == 1
        assert dataset.name == "Test Dataset"
        assert dataset.description == "Test dataset description"
        assert dataset.data_type == "seismic"
        assert dataset.file_path == "/test/data/test.sgy"
        assert dataset.file_size == 1024000
        assert dataset.file_format == "SEG-Y"
        assert dataset.metadata == {"test": "value"}
        assert dataset.coordinates == {"lat": 48.8566, "lng": 2.3522}
        assert dataset.dimensions == {"width": 100, "height": 100, "depth": 50}
        assert dataset.resolution == {"x": 25.0, "y": 25.0, "z": 4.0}
        assert dataset.project_id == 1
