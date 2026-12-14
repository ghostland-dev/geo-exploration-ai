"""
Tests de performance
"""

import pytest
import time
import threading
import psutil
import os
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import tempfile
import json

class TestAPIPerformance:
    """Tests de performance de l'API"""
    
    def test_response_time_health_check(self, test_client):
        """Test du temps de réponse du health check"""
        start_time = time.time()
        response = test_client.get("/api/health")
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 0.1  # Moins de 100ms
    
    def test_response_time_authentication(self, test_client, test_user_data):
        """Test du temps de réponse de l'authentification"""
        # Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # Mesurer le temps de connexion
        start_time = time.time()
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 1.0  # Moins d'une seconde
    
    def test_response_time_data_operations(self, test_client, test_user_data, test_project_data):
        """Test du temps de réponse des opérations de données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Mesurer le temps de création de projet
        start_time = time.time()
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 201
        assert response_time < 2.0  # Moins de 2 secondes
        
        # Mesurer le temps de récupération de projet
        project_data = response.json()
        start_time = time.time()
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=headers)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 0.5  # Moins de 500ms
    
    def test_response_time_analysis_operations(self, test_client, test_user_data, test_project_data, test_dataset_data):
        """Test du temps de réponse des opérations d'analyse"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un projet et un dataset
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        test_dataset_data["project_id"] = project_data["id"]
        response = test_client.post("/api/datasets/", json=test_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # Mesurer le temps d'analyse sismique
        with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_analyzer:
            mock_instance = MagicMock()
            mock_instance.load_data.return_value = True
            mock_instance.preprocess_data.return_value = True
            mock_instance.extract_attributes.return_value = {}
            mock_instance.detect_geological_features.return_value = {}
            mock_instance.generate_report.return_value = {"summary": "Analysis completed"}
            mock_analyzer.return_value = mock_instance
            
            start_time = time.time()
            response = test_client.post("/api/seismic/analyze", json={
                "file_path": dataset_data["file_path"],
                "parameters": {}
            }, headers=headers)
            end_time = time.time()
            
            response_time = end_time - start_time
            assert response.status_code == 200
            assert response_time < 5.0  # Moins de 5 secondes
    
    def test_concurrent_requests(self, test_client, test_user_data):
        """Test de requêtes concurrentes"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Fonction pour faire une requête
        def make_request():
            response = test_client.get("/api/auth/me", headers=headers)
            return response.status_code == 200
        
        # Créer 20 threads pour faire des requêtes simultanées
        threads = []
        results = []
        
        start_time = time.time()
        for _ in range(20):
            thread = threading.Thread(target=lambda: results.append(make_request()))
            threads.append(thread)
            thread.start()
        
        # Attendre que tous les threads se terminent
        for thread in threads:
            thread.join()
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # Vérifier que toutes les requêtes ont réussi
        assert len(results) == 20
        assert all(results)
        assert total_time < 10.0  # Moins de 10 secondes pour 20 requêtes
    
    def test_memory_usage(self, test_client, test_user_data, test_project_data):
        """Test d'utilisation de la mémoire"""
        # Mesurer la mémoire avant les opérations
        process = psutil.Process(os.getpid())
        memory_before = process.memory_info().rss / 1024 / 1024  # MB
        
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer plusieurs projets
        for i in range(10):
            project_data = {
                "name": f"Test Project {i}",
                "description": f"Test project description {i}",
                "status": "active",
                "location": f"Test Location {i}",
                "coordinates": {"lat": 48.8566 + i * 0.01, "lng": 2.3522 + i * 0.01},
                "area_km2": 100.0 + i * 10,
                "depth_m": 1000.0 + i * 100
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            assert response.status_code == 201
        
        # Mesurer la mémoire après les opérations
        memory_after = process.memory_info().rss / 1024 / 1024  # MB
        memory_increase = memory_after - memory_before
        
        # Vérifier que l'augmentation de mémoire est raisonnable
        assert memory_increase < 100  # Moins de 100 MB d'augmentation
    
    def test_large_payload_handling(self, test_client, test_user_data):
        """Test de gestion de payloads volumineux"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un payload volumineux
        large_data = {
            "name": "Large Project",
            "description": "Large project description",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0,
            "large_metadata": {
                "large_array": [i for i in range(10000)],
                "large_string": "x" * 100000,
                "nested_data": {
                    "level1": {
                        "level2": {
                            "level3": [i for i in range(1000)]
                        }
                    }
                }
            }
        }
        
        start_time = time.time()
        response = test_client.post("/api/projects/", json=large_data, headers=headers)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 201
        assert response_time < 5.0  # Moins de 5 secondes

class TestDatabasePerformance:
    """Tests de performance de la base de données"""
    
    def test_database_query_performance(self, test_client, test_user_data, test_project_data):
        """Test de performance des requêtes de base de données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer plusieurs projets
        project_ids = []
        for i in range(50):
            project_data = {
                "name": f"Test Project {i}",
                "description": f"Test project description {i}",
                "status": "active",
                "location": f"Test Location {i}",
                "coordinates": {"lat": 48.8566 + i * 0.01, "lng": 2.3522 + i * 0.01},
                "area_km2": 100.0 + i * 10,
                "depth_m": 1000.0 + i * 100
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            assert response.status_code == 201
            project_ids.append(response.json()["id"])
        
        # Mesurer le temps de récupération de tous les projets
        start_time = time.time()
        response = test_client.get("/api/projects/", headers=headers)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert len(response.json()) == 50
        assert response_time < 2.0  # Moins de 2 secondes
        
        # Mesurer le temps de récupération d'un projet spécifique
        start_time = time.time()
        response = test_client.get(f"/api/projects/{project_ids[0]}", headers=headers)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 0.5  # Moins de 500ms
    
    def test_database_insert_performance(self, test_client, test_user_data):
        """Test de performance des insertions en base de données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Mesurer le temps d'insertion de plusieurs projets
        start_time = time.time()
        for i in range(100):
            project_data = {
                "name": f"Test Project {i}",
                "description": f"Test project description {i}",
                "status": "active",
                "location": f"Test Location {i}",
                "coordinates": {"lat": 48.8566 + i * 0.01, "lng": 2.3522 + i * 0.01},
                "area_km2": 100.0 + i * 10,
                "depth_m": 1000.0 + i * 100
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            assert response.status_code == 201
        end_time = time.time()
        
        total_time = end_time - start_time
        average_time = total_time / 100
        
        assert total_time < 30.0  # Moins de 30 secondes pour 100 insertions
        assert average_time < 0.3  # Moins de 300ms par insertion
    
    def test_database_update_performance(self, test_client, test_user_data, test_project_data):
        """Test de performance des mises à jour en base de données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # Mesurer le temps de mise à jour du projet
        start_time = time.time()
        for i in range(50):
            updated_data = {
                "name": f"Updated Project {i}",
                "description": f"Updated project description {i}",
                "status": "active",
                "location": f"Updated Location {i}",
                "coordinates": {"lat": 48.8566 + i * 0.01, "lng": 2.3522 + i * 0.01},
                "area_km2": 200.0 + i * 10,
                "depth_m": 2000.0 + i * 100
            }
            response = test_client.put(f"/api/projects/{project_data['id']}", json=updated_data, headers=headers)
            assert response.status_code == 200
        end_time = time.time()
        
        total_time = end_time - start_time
        average_time = total_time / 50
        
        assert total_time < 15.0  # Moins de 15 secondes pour 50 mises à jour
        assert average_time < 0.3  # Moins de 300ms par mise à jour
    
    def test_database_delete_performance(self, test_client, test_user_data, test_project_data):
        """Test de performance des suppressions en base de données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer plusieurs projets
        project_ids = []
        for i in range(50):
            project_data = {
                "name": f"Test Project {i}",
                "description": f"Test project description {i}",
                "status": "active",
                "location": f"Test Location {i}",
                "coordinates": {"lat": 48.8566 + i * 0.01, "lng": 2.3522 + i * 0.01},
                "area_km2": 100.0 + i * 10,
                "depth_m": 1000.0 + i * 100
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            assert response.status_code == 201
            project_ids.append(response.json()["id"])
        
        # Mesurer le temps de suppression des projets
        start_time = time.time()
        for project_id in project_ids:
            response = test_client.delete(f"/api/projects/{project_id}", headers=headers)
            assert response.status_code == 200
        end_time = time.time()
        
        total_time = end_time - start_time
        average_time = total_time / 50
        
        assert total_time < 10.0  # Moins de 10 secondes pour 50 suppressions
        assert average_time < 0.2  # Moins de 200ms par suppression

class TestFileHandlingPerformance:
    """Tests de performance de la gestion des fichiers"""
    
    def test_file_upload_performance(self, test_client, test_user_data, test_project_data):
        """Test de performance d'upload de fichiers"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # Créer des fichiers de différentes tailles
        file_sizes = [1024, 10240, 102400, 1024000]  # 1KB, 10KB, 100KB, 1MB
        
        for size in file_sizes:
            # Créer un fichier temporaire
            with tempfile.NamedTemporaryFile(suffix=".sgy", delete=False) as temp_file:
                temp_file.write(b"x" * size)
                temp_file_path = temp_file.name
            
            try:
                # Mesurer le temps d'upload
                start_time = time.time()
                with open(temp_file_path, "rb") as f:
                    files = {"file": (f"test_{size}.sgy", f, "application/octet-stream")}
                    data = {
                        "name": f"Test Dataset {size}",
                        "description": f"Test dataset description {size}",
                        "data_type": "seismic",
                        "project_id": project_data["id"]
                    }
                    
                    response = test_client.post("/api/datasets/upload", files=files, data=data, headers=headers)
                    end_time = time.time()
                
                response_time = end_time - start_time
                assert response.status_code == 201
                
                # Vérifier que le temps d'upload est raisonnable
                if size <= 1024:  # 1KB
                    assert response_time < 1.0
                elif size <= 10240:  # 10KB
                    assert response_time < 2.0
                elif size <= 102400:  # 100KB
                    assert response_time < 5.0
                else:  # 1MB
                    assert response_time < 10.0
            
            finally:
                # Nettoyer le fichier temporaire
                if os.path.exists(temp_file_path):
                    os.unlink(temp_file_path)
    
    def test_file_download_performance(self, test_client, test_user_data, test_project_data, test_dataset_data):
        """Test de performance de téléchargement de fichiers"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un projet et un dataset
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        test_dataset_data["project_id"] = project_data["id"]
        response = test_client.post("/api/datasets/", json=test_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # Mesurer le temps de téléchargement
        start_time = time.time()
        response = test_client.get(f"/api/datasets/{dataset_data['id']}/download", headers=headers)
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 2.0  # Moins de 2 secondes

class TestAnalysisPerformance:
    """Tests de performance des analyses"""
    
    def test_seismic_analysis_performance(self, test_client, test_user_data, test_project_data, test_dataset_data):
        """Test de performance de l'analyse sismique"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un projet et un dataset
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        test_dataset_data["project_id"] = project_data["id"]
        response = test_client.post("/api/datasets/", json=test_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # Mesurer le temps d'analyse sismique
        with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_analyzer:
            mock_instance = MagicMock()
            mock_instance.load_data.return_value = True
            mock_instance.preprocess_data.return_value = True
            mock_instance.extract_attributes.return_value = {}
            mock_instance.detect_geological_features.return_value = {}
            mock_instance.generate_report.return_value = {"summary": "Analysis completed"}
            mock_analyzer.return_value = mock_instance
            
            start_time = time.time()
            response = test_client.post("/api/seismic/analyze", json={
                "file_path": dataset_data["file_path"],
                "parameters": {
                    "threshold": 0.5,
                    "use_ml": True
                }
            }, headers=headers)
            end_time = time.time()
            
            response_time = end_time - start_time
            assert response.status_code == 200
            assert response_time < 10.0  # Moins de 10 secondes
    
    def test_multimodal_fusion_performance(self, test_client, test_user_data, test_project_data):
        """Test de performance de la fusion multimodale"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Mesurer le temps de fusion multimodale
        with patch('src.multimodal_analysis.multimodal_fusion.MultimodalFusion') as mock_fusion:
            mock_instance = MagicMock()
            mock_instance.fuse_seismic_geophysical.return_value = {"fused_features": "fused_data.bin"}
            mock_instance.fuse_satellite_text.return_value = {"fused_features": "fused_data.bin"}
            mock_instance.create_complete_feature_set.return_value = {"complete_features": "complete_data.bin"}
            mock_instance.train_fusion_model.return_value = {"model_path": "fusion_model.pkl", "accuracy": 0.85}
            mock_instance.predict_geological_potential.return_value = {"potential_scores": [0.8, 0.6, 0.9]}
            mock_fusion.return_value = mock_instance
            
            start_time = time.time()
            response = test_client.post("/api/multimodal/fuse", json={
                "seismic_data": "/test/data/seismic.sgy",
                "geophysical_data": "/test/data/geophysical.csv",
                "satellite_data": "/test/data/satellite.tif",
                "text_data": "/test/data/text.pdf",
                "parameters": {
                    "fusion_method": "ensemble",
                    "ml_model": "random_forest"
                }
            }, headers=headers)
            end_time = time.time()
            
            response_time = end_time - start_time
            assert response.status_code == 200
            assert response_time < 15.0  # Moins de 15 secondes
    
    def test_3d_modeling_performance(self, test_client, test_user_data, test_project_data):
        """Test de performance de la modélisation 3D"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Mesurer le temps de modélisation 3D
        with patch('src.modeling_3d.subsurface_modeler.SubsurfaceModeler') as mock_modeler:
            mock_instance = MagicMock()
            mock_instance.create_3d_grid.return_value = {"grid": "3d_grid.bin"}
            mock_instance.interpolate_data.return_value = {"interpolated_data": "interpolated_data.bin"}
            mock_instance.create_geological_model.return_value = {"model": "geological_model.bin"}
            mock_instance.predict_mineral_potential.return_value = {"potential_map": "potential_map.bin"}
            mock_modeler.return_value = mock_instance
            
            start_time = time.time()
            response = test_client.post("/api/3d/model", json={
                "seismic_data": "/test/data/seismic.sgy",
                "geophysical_data": "/test/data/geophysical.csv",
                "parameters": {
                    "grid_resolution": 25.0,
                    "interpolation_method": "kriging",
                    "model_type": "geological"
                }
            }, headers=headers)
            end_time = time.time()
            
            response_time = end_time - start_time
            assert response.status_code == 200
            assert response_time < 20.0  # Moins de 20 secondes
