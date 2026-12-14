"""
Tests de base de données
"""

import pytest
from sqlalchemy.orm import Session
from src.database.database_manager import DatabaseManager
from src.database.models import User, Project, Dataset, Analysis, Report, Model3D, DrillingLocation
from src.database.migrations import MigrationManager, get_base_migrations
from src.database.seed_data import seed_database

class TestDatabaseManager:
    """Tests pour le gestionnaire de base de données"""
    
    def test_database_connection(self, test_engine):
        """Test de connexion à la base de données"""
        with test_engine.connect() as connection:
            result = connection.execute("SELECT 1")
            assert result.fetchone()[0] == 1
    
    def test_create_tables(self, test_engine):
        """Test de création des tables"""
        from src.database.models import Base
        Base.metadata.create_all(bind=test_engine)
        
        # Vérifier que les tables existent
        with test_engine.connect() as connection:
            result = connection.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)
            tables = [row[0] for row in result]
            
            expected_tables = [
                'users', 'projects', 'datasets', 'analyses', 
                'reports', 'models_3d', 'drilling_locations'
            ]
            
            for table in expected_tables:
                assert table in tables
    
    def test_drop_tables(self, test_engine):
        """Test de suppression des tables"""
        from src.database.models import Base
        Base.metadata.create_all(bind=test_engine)
        Base.metadata.drop_all(bind=test_engine)
        
        # Vérifier que les tables n'existent plus
        with test_engine.connect() as connection:
            result = connection.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)
            tables = [row[0] for row in result]
            
            expected_tables = [
                'users', 'projects', 'datasets', 'analyses', 
                'reports', 'models_3d', 'drilling_locations'
            ]
            
            for table in expected_tables:
                assert table not in tables
    
    def test_get_session(self, test_engine):
        """Test de récupération d'une session"""
        db_manager = DatabaseManager()
        session = db_manager.get_session()
        
        assert session is not None
        assert isinstance(session, Session)
        
        session.close()
    
    def test_test_connection(self, test_engine):
        """Test de test de connexion"""
        db_manager = DatabaseManager()
        result = db_manager.test_connection()
        
        assert result is True
    
    def test_get_database_info(self, test_engine):
        """Test de récupération des informations de base de données"""
        db_manager = DatabaseManager()
        info = db_manager.get_database_info()
        
        assert "version" in info
        assert "tables" in info
        assert "size" in info
        assert "connection_status" in info
        assert info["connection_status"] == "connected"

class TestDatabaseModels:
    """Tests pour les modèles de base de données"""
    
    def test_user_creation(self, test_db):
        """Test de création d'utilisateur"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password",
            full_name="Test User",
            role="viewer"
        )
        
        test_db.add(user)
        test_db.commit()
        
        # Vérifier que l'utilisateur a été créé
        created_user = test_db.query(User).filter(User.username == "testuser").first()
        assert created_user is not None
        assert created_user.email == "test@example.com"
        assert created_user.full_name == "Test User"
        assert created_user.role == "viewer"
    
    def test_project_creation(self, test_db):
        """Test de création de projet"""
        # Créer un utilisateur d'abord
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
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
        
        test_db.add(project)
        test_db.commit()
        
        # Vérifier que le projet a été créé
        created_project = test_db.query(Project).filter(Project.name == "Test Project").first()
        assert created_project is not None
        assert created_project.description == "Test project description"
        assert created_project.status == "active"
        assert created_project.created_by == "testuser"
    
    def test_dataset_creation(self, test_db):
        """Test de création de dataset"""
        # Créer un utilisateur et un projet d'abord
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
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
            project_id=project.id
        )
        
        test_db.add(dataset)
        test_db.commit()
        
        # Vérifier que le dataset a été créé
        created_dataset = test_db.query(Dataset).filter(Dataset.name == "Test Dataset").first()
        assert created_dataset is not None
        assert created_dataset.data_type == "seismic"
        assert created_dataset.file_path == "/test/data/test.sgy"
        assert created_dataset.project_id == project.id
    
    def test_analysis_creation(self, test_db):
        """Test de création d'analyse"""
        # Créer un utilisateur, un projet et un dataset d'abord
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        dataset = Dataset(
            name="Test Dataset",
            description="Test dataset description",
            data_type="seismic",
            file_path="/test/data/test.sgy",
            project_id=project.id
        )
        test_db.add(dataset)
        test_db.commit()
        
        analysis = Analysis(
            name="Test Analysis",
            description="Test analysis description",
            analysis_type="seismic_attributes",
            status="pending",
            parameters={"threshold": 0.5, "use_ml": True},
            user_id=user.id,
            project_id=project.id,
            dataset_id=dataset.id
        )
        
        test_db.add(analysis)
        test_db.commit()
        
        # Vérifier que l'analyse a été créée
        created_analysis = test_db.query(Analysis).filter(Analysis.name == "Test Analysis").first()
        assert created_analysis is not None
        assert created_analysis.analysis_type == "seismic_attributes"
        assert created_analysis.status == "pending"
        assert created_analysis.user_id == user.id
        assert created_analysis.project_id == project.id
        assert created_analysis.dataset_id == dataset.id
    
    def test_report_creation(self, test_db):
        """Test de création de rapport"""
        # Créer un utilisateur et un projet d'abord
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        report = Report(
            title="Test Report",
            description="Test report description",
            report_type="exploration_report",
            content={"summary": "Test summary", "findings": ["Test finding"]},
            file_path="/test/reports/test.pdf",
            file_format="PDF",
            user_id=user.id,
            project_id=project.id
        )
        
        test_db.add(report)
        test_db.commit()
        
        # Vérifier que le rapport a été créé
        created_report = test_db.query(Report).filter(Report.title == "Test Report").first()
        assert created_report is not None
        assert created_report.report_type == "exploration_report"
        assert created_report.user_id == user.id
        assert created_report.project_id == project.id
    
    def test_model_3d_creation(self, test_db):
        """Test de création de modèle 3D"""
        # Créer un projet d'abord
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        model_3d = Model3D(
            name="Test 3D Model",
            description="Test 3D model description",
            model_type="subsurface_model",
            vertices={"count": 1000, "data": "test_vertices.bin"},
            faces={"count": 500, "data": "test_faces.bin"},
            properties={"velocity": "test_velocity.bin"},
            dimensions={"width": 100.0, "height": 100.0, "depth": 100.0},
            resolution={"x": 10.0, "y": 10.0, "z": 10.0},
            project_id=project.id
        )
        
        test_db.add(model_3d)
        test_db.commit()
        
        # Vérifier que le modèle 3D a été créé
        created_model = test_db.query(Model3D).filter(Model3D.name == "Test 3D Model").first()
        assert created_model is not None
        assert created_model.model_type == "subsurface_model"
        assert created_model.project_id == project.id
    
    def test_drilling_location_creation(self, test_db):
        """Test de création d'emplacement de forage"""
        # Créer un projet d'abord
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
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
            project_id=project.id
        )
        
        test_db.add(drilling_location)
        test_db.commit()
        
        # Vérifier que l'emplacement de forage a été créé
        created_location = test_db.query(DrillingLocation).filter(DrillingLocation.name == "Test Drilling Location").first()
        assert created_location is not None
        assert created_location.geological_score == 0.75
        assert created_location.project_id == project.id

class TestDatabaseRelationships:
    """Tests pour les relations entre modèles"""
    
    def test_user_project_relationship(self, test_db):
        """Test de relation utilisateur-projet"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        # Vérifier la relation
        assert project.owner.username == "testuser"
        assert user.projects[0].name == "Test Project"
    
    def test_project_dataset_relationship(self, test_db):
        """Test de relation projet-dataset"""
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        dataset = Dataset(
            name="Test Dataset",
            description="Test dataset description",
            data_type="seismic",
            file_path="/test/data/test.sgy",
            project_id=project.id
        )
        test_db.add(dataset)
        test_db.commit()
        
        # Vérifier la relation
        assert dataset.project.name == "Test Project"
        assert project.datasets[0].name == "Test Dataset"
    
    def test_user_analysis_relationship(self, test_db):
        """Test de relation utilisateur-analyse"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        analysis = Analysis(
            name="Test Analysis",
            description="Test analysis description",
            analysis_type="seismic_attributes",
            status="pending",
            user_id=user.id,
            project_id=project.id
        )
        test_db.add(analysis)
        test_db.commit()
        
        # Vérifier la relation
        assert analysis.user.username == "testuser"
        assert user.analyses[0].name == "Test Analysis"
    
    def test_project_analysis_relationship(self, test_db):
        """Test de relation projet-analyse"""
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        analysis = Analysis(
            name="Test Analysis",
            description="Test analysis description",
            analysis_type="seismic_attributes",
            status="pending",
            user_id=user.id,
            project_id=project.id
        )
        test_db.add(analysis)
        test_db.commit()
        
        # Vérifier la relation
        assert analysis.project.name == "Test Project"
        assert project.analyses[0].name == "Test Analysis"

class TestDatabaseConstraints:
    """Tests pour les contraintes de base de données"""
    
    def test_unique_username_constraint(self, test_db):
        """Test de contrainte d'unicité du nom d'utilisateur"""
        user1 = User(
            username="testuser",
            email="test1@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user1)
        test_db.commit()
        
        user2 = User(
            username="testuser",
            email="test2@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user2)
        
        # La contrainte d'unicité doit empêcher la création du deuxième utilisateur
        with pytest.raises(Exception):
            test_db.commit()
    
    def test_unique_email_constraint(self, test_db):
        """Test de contrainte d'unicité de l'email"""
        user1 = User(
            username="testuser1",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user1)
        test_db.commit()
        
        user2 = User(
            username="testuser2",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user2)
        
        # La contrainte d'unicité doit empêcher la création du deuxième utilisateur
        with pytest.raises(Exception):
            test_db.commit()
    
    def test_foreign_key_constraint(self, test_db):
        """Test de contrainte de clé étrangère"""
        # Essayer de créer un projet avec un utilisateur inexistant
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="nonexistent_user"
        )
        test_db.add(project)
        
        # La contrainte de clé étrangère doit empêcher la création du projet
        with pytest.raises(Exception):
            test_db.commit()

class TestDatabaseIndexes:
    """Tests pour les index de base de données"""
    
    def test_user_indexes(self, test_db):
        """Test des index utilisateur"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password"
        )
        test_db.add(user)
        test_db.commit()
        
        # Vérifier que les index existent
        with test_db.bind.connect() as connection:
            result = connection.execute("""
                SELECT indexname 
                FROM pg_indexes 
                WHERE tablename = 'users'
            """)
            indexes = [row[0] for row in result]
            
            assert 'idx_users_username' in indexes
            assert 'idx_users_email' in indexes
    
    def test_project_indexes(self, test_db):
        """Test des index projet"""
        project = Project(
            name="Test Project",
            description="Test project description",
            status="active",
            created_by="testuser"
        )
        test_db.add(project)
        test_db.commit()
        
        # Vérifier que les index existent
        with test_db.bind.connect() as connection:
            result = connection.execute("""
                SELECT indexname 
                FROM pg_indexes 
                WHERE tablename = 'projects'
            """)
            indexes = [row[0] for row in result]
            
            assert 'idx_projects_created_by' in indexes
            assert 'idx_projects_status' in indexes

class TestDatabaseMigrations:
    """Tests pour les migrations de base de données"""
    
    def test_migration_manager_initialization(self, test_engine):
        """Test d'initialisation du gestionnaire de migrations"""
        migration_manager = MigrationManager("sqlite:///./test.db")
        assert migration_manager is not None
        assert migration_manager.migrations_table == "schema_migrations"
    
    def test_get_base_migrations(self):
        """Test de récupération des migrations de base"""
        migrations = get_base_migrations()
        assert len(migrations) > 0
        
        # Vérifier la structure des migrations
        for migration in migrations:
            assert "version" in migration
            assert "description" in migration
            assert "sql" in migration
            assert "checksum" in migration
    
    def test_migration_application(self, test_engine):
        """Test d'application des migrations"""
        migration_manager = MigrationManager("sqlite:///./test.db")
        
        # Appliquer une migration de test
        test_migration = {
            "version": "999",
            "description": "Test migration",
            "sql": "CREATE TABLE test_table (id INTEGER PRIMARY KEY)",
            "checksum": "test_checksum"
        }
        
        migration_manager.apply_migration(
            test_migration["version"],
            test_migration["description"],
            test_migration["sql"],
            test_migration["checksum"]
        )
        
        # Vérifier que la migration a été appliquée
        applied_migrations = migration_manager.get_applied_migrations()
        assert "999" in applied_migrations
        
        # Vérifier que la table a été créée
        with test_engine.connect() as connection:
            result = connection.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='test_table'
            """)
            assert result.fetchone() is not None

class TestDatabaseSeedData:
    """Tests pour les données de base"""
    
    def test_seed_database(self, test_db):
        """Test de remplissage de la base de données"""
        # Remplir la base de données avec des données d'exemple
        result = seed_database()
        assert result is True
        
        # Vérifier que les données ont été créées
        users = test_db.query(User).all()
        projects = test_db.query(Project).all()
        datasets = test_db.query(Dataset).all()
        analyses = test_db.query(Analysis).all()
        reports = test_db.query(Report).all()
        models_3d = test_db.query(Model3D).all()
        drilling_locations = test_db.query(DrillingLocation).all()
        
        assert len(users) > 0
        assert len(projects) > 0
        assert len(datasets) > 0
        assert len(analyses) > 0
        assert len(reports) > 0
        assert len(models_3d) > 0
        assert len(drilling_locations) > 0
