"""
Tests d'intégration
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import tempfile
import os
import json

class TestEndToEndWorkflow:
    """Tests de workflow complet"""
    
    def test_complete_geological_analysis_workflow(self, test_client, test_user_data, test_project_data, test_dataset_data):
        """Test du workflow complet d'analyse géologique"""
        
        # 1. Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        user_data = response.json()
        
        # 2. Se connecter
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # 3. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 4. Créer un dataset
        test_dataset_data["project_id"] = project_data["id"]
        response = test_client.post("/api/datasets/", json=test_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # 5. Effectuer une analyse sismique
        with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_analyzer:
            mock_instance = MagicMock()
            mock_instance.load_data.return_value = True
            mock_instance.preprocess_data.return_value = True
            mock_instance.extract_attributes.return_value = {
                "envelope": "envelope_data.bin",
                "instantaneous_frequency": "freq_data.bin"
            }
            mock_instance.detect_geological_features.return_value = {
                "faults": 10,
                "channels": 5,
                "reservoirs": 2
            }
            mock_instance.generate_report.return_value = {
                "summary": "Seismic analysis completed",
                "confidence": 0.85
            }
            mock_analyzer.return_value = mock_instance
            
            response = test_client.post("/api/seismic/analyze", json={
                "file_path": test_dataset_data["file_path"],
                "parameters": {
                    "threshold": 0.5,
                    "use_ml": True
                }
            }, headers=headers)
            
            assert response.status_code == 200
            analysis_data = response.json()
            assert analysis_data["status"] == "success"
        
        # 6. Effectuer une analyse géophysique
        with patch('src.multimodal_analysis.geophysical_analyzer.GeophysicalAnalyzer') as mock_analyzer:
            mock_instance = MagicMock()
            mock_instance.load_data.return_value = True
            mock_instance.process_magnetic_data.return_value = True
            mock_instance.detect_geological_structures.return_value = {
                "anomalies": 8,
                "structures": 12
            }
            mock_instance.generate_report.return_value = {
                "summary": "Geophysical analysis completed",
                "confidence": 0.78
            }
            mock_analyzer.return_value = mock_instance
            
            response = test_client.post("/api/geophysical/analyze", json={
                "file_path": "/test/data/geophysical.csv",
                "data_type": "magnetic",
                "parameters": {
                    "reduction_to_pole": True
                }
            }, headers=headers)
            
            assert response.status_code == 200
            analysis_data = response.json()
            assert analysis_data["status"] == "success"
        
        # 7. Effectuer une fusion multimodale
        with patch('src.multimodal_analysis.multimodal_fusion.MultimodalFusion') as mock_fusion:
            mock_instance = MagicMock()
            mock_instance.fuse_seismic_geophysical.return_value = {
                "fused_features": "fused_data.bin"
            }
            mock_instance.create_complete_feature_set.return_value = {
                "complete_features": "complete_data.bin"
            }
            mock_instance.train_fusion_model.return_value = {
                "model_path": "fusion_model.pkl",
                "accuracy": 0.85
            }
            mock_instance.predict_geological_potential.return_value = {
                "potential_scores": [0.8, 0.6, 0.9],
                "confidence": 0.82
            }
            mock_fusion.return_value = mock_instance
            
            response = test_client.post("/api/multimodal/fuse", json={
                "seismic_data": test_dataset_data["file_path"],
                "geophysical_data": "/test/data/geophysical.csv",
                "satellite_data": "/test/data/satellite.tif",
                "text_data": "/test/data/text.pdf",
                "parameters": {
                    "fusion_method": "ensemble"
                }
            }, headers=headers)
            
            assert response.status_code == 200
            fusion_data = response.json()
            assert fusion_data["status"] == "success"
        
        # 8. Créer un modèle 3D
        with patch('src.modeling_3d.subsurface_modeler.SubsurfaceModeler') as mock_modeler:
            mock_instance = MagicMock()
            mock_instance.create_3d_grid.return_value = {
                "grid": "3d_grid.bin"
            }
            mock_instance.interpolate_data.return_value = {
                "interpolated_data": "interpolated_data.bin"
            }
            mock_instance.create_geological_model.return_value = {
                "model": "geological_model.bin"
            }
            mock_instance.predict_mineral_potential.return_value = {
                "potential_map": "potential_map.bin"
            }
            mock_modeler.return_value = mock_instance
            
            response = test_client.post("/api/3d/model", json={
                "seismic_data": test_dataset_data["file_path"],
                "geophysical_data": "/test/data/geophysical.csv",
                "parameters": {
                    "grid_resolution": 25.0,
                    "model_type": "geological"
                }
            }, headers=headers)
            
            assert response.status_code == 200
            model_data = response.json()
            assert model_data["status"] == "success"
        
        # 9. Optimiser les emplacements de forage
        with patch('src.modeling_3d.drilling_optimizer.DrillingOptimizer') as mock_optimizer:
            mock_instance = MagicMock()
            mock_instance.evaluate_drilling_locations.return_value = {
                "locations": [
                    {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000}
                ]
            }
            mock_instance.optimize_locations.return_value = {
                "optimized_locations": [
                    {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000}
                ],
                "optimization_score": 0.85
            }
            mock_optimizer.return_value = mock_instance
            
            response = test_client.post("/api/drilling/optimize", json={
                "locations": [
                    {"lat": 48.8566, "lng": 2.3522, "depth": 1000.0}
                ],
                "constraints": {
                    "max_cost": 5000000.0,
                    "max_risk": 0.5
                }
            }, headers=headers)
            
            assert response.status_code == 200
            optimization_data = response.json()
            assert optimization_data["status"] == "success"
        
        # 10. Générer un rapport final
        with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_seismic, \
             patch('src.multimodal_analysis.geophysical_analyzer.GeophysicalAnalyzer') as mock_geophysical, \
             patch('src.multimodal_analysis.satellite_analyzer.SatelliteAnalyzer') as mock_satellite, \
             patch('src.multimodal_analysis.text_analyzer.TextAnalyzer') as mock_text:
            
            # Configurer les mocks
            mock_seismic_instance = MagicMock()
            mock_seismic_instance.generate_report.return_value = {
                "summary": "Seismic analysis completed"
            }
            mock_seismic.return_value = mock_seismic_instance
            
            mock_geophysical_instance = MagicMock()
            mock_geophysical_instance.generate_report.return_value = {
                "summary": "Geophysical analysis completed"
            }
            mock_geophysical.return_value = mock_geophysical_instance
            
            mock_satellite_instance = MagicMock()
            mock_satellite_instance.generate_report.return_value = {
                "summary": "Satellite analysis completed"
            }
            mock_satellite.return_value = mock_satellite_instance
            
            mock_text_instance = MagicMock()
            mock_text_instance.generate_report.return_value = {
                "summary": "Text analysis completed"
            }
            mock_text.return_value = mock_text_instance
            
            response = test_client.post("/api/reports/multimodal", json={
                "seismic_data": test_dataset_data["file_path"],
                "geophysical_data": "/test/data/geophysical.csv",
                "satellite_data": "/test/data/satellite.tif",
                "text_data": "/test/data/text.pdf",
                "parameters": {
                    "format": "PDF"
                }
            }, headers=headers)
            
            assert response.status_code == 200
            report_data = response.json()
            assert report_data["status"] == "success"
    
    def test_data_consistency_across_workflow(self, test_client, test_user_data, test_project_data):
        """Test de cohérence des données à travers le workflow"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Vérifier que le projet est visible dans la liste
        response = test_client.get("/api/projects/", headers=headers)
        assert response.status_code == 200
        projects = response.json()
        assert len(projects) > 0
        assert any(p["id"] == project_data["id"] for p in projects)
        
        # 4. Vérifier que le projet peut être récupéré individuellement
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=headers)
        assert response.status_code == 200
        retrieved_project = response.json()
        assert retrieved_project["id"] == project_data["id"]
        assert retrieved_project["name"] == project_data["name"]
        
        # 5. Mettre à jour le projet
        updated_data = {
            "name": "Updated Project Name",
            "description": "Updated description"
        }
        response = test_client.put(f"/api/projects/{project_data['id']}", json=updated_data, headers=headers)
        assert response.status_code == 200
        updated_project = response.json()
        assert updated_project["name"] == "Updated Project Name"
        
        # 6. Vérifier que les changements sont persistés
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=headers)
        assert response.status_code == 200
        final_project = response.json()
        assert final_project["name"] == "Updated Project Name"
        assert final_project["description"] == "Updated description"
    
    def test_error_recovery_in_workflow(self, test_client, test_user_data, test_project_data):
        """Test de récupération d'erreur dans le workflow"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Essayer d'effectuer une analyse avec des données invalides
        response = test_client.post("/api/seismic/analyze", json={
            "file_path": "/nonexistent/file.sgy",
            "parameters": {}
        }, headers=headers)
        
        # L'API doit gérer l'erreur gracieusement
        assert response.status_code in [400, 500]
        error_data = response.json()
        assert "detail" in error_data
        
        # 4. Vérifier que le projet est toujours accessible après l'erreur
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=headers)
        assert response.status_code == 200
        project = response.json()
        assert project["id"] == project_data["id"]
        
        # 5. Essayer une analyse valide après l'erreur
        with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_analyzer:
            mock_instance = MagicMock()
            mock_instance.load_data.return_value = True
            mock_instance.preprocess_data.return_value = True
            mock_instance.extract_attributes.return_value = {}
            mock_instance.detect_geological_features.return_value = {}
            mock_instance.generate_report.return_value = {"summary": "Analysis completed"}
            mock_analyzer.return_value = mock_instance
            
            response = test_client.post("/api/seismic/analyze", json={
                "file_path": "/test/data/test.sgy",
                "parameters": {}
            }, headers=headers)
            
            assert response.status_code == 200
            analysis_data = response.json()
            assert analysis_data["status"] == "success"

class TestDatabaseIntegration:
    """Tests d'intégration avec la base de données"""
    
    def test_database_transaction_rollback(self, test_client, test_user_data, test_project_data):
        """Test de rollback de transaction en cas d'erreur"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Essayer de créer un dataset avec des données invalides
        invalid_dataset_data = {
            "name": "Invalid Dataset",
            "data_type": "invalid_type",  # Type invalide
            "file_path": "/test/data/test.sgy",
            "project_id": project_data["id"]
        }
        
        response = test_client.post("/api/datasets/", json=invalid_dataset_data, headers=headers)
        assert response.status_code == 422  # Erreur de validation
        
        # 4. Vérifier que le projet n'a pas été affecté par l'erreur
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=headers)
        assert response.status_code == 200
        project = response.json()
        assert project["id"] == project_data["id"]
        assert project["name"] == project_data["name"]
    
    def test_database_constraint_enforcement(self, test_client, test_user_data):
        """Test de respect des contraintes de base de données"""
        
        # 1. Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # 2. Essayer de créer un autre utilisateur avec le même nom
        duplicate_user_data = test_user_data.copy()
        duplicate_user_data["email"] = "different@example.com"
        
        response = test_client.post("/api/auth/register", json=duplicate_user_data)
        assert response.status_code == 400  # Contrainte d'unicité violée
        
        # 3. Essayer de créer un autre utilisateur avec le même email
        duplicate_user_data = test_user_data.copy()
        duplicate_user_data["username"] = "different_username"
        
        response = test_client.post("/api/auth/register", json=duplicate_user_data)
        assert response.status_code == 400  # Contrainte d'unicité violée
    
    def test_database_relationship_integrity(self, test_client, test_user_data, test_project_data, test_dataset_data):
        """Test d'intégrité des relations de base de données"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Créer un dataset lié au projet
        test_dataset_data["project_id"] = project_data["id"]
        response = test_client.post("/api/datasets/", json=test_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # 4. Vérifier que le dataset est lié au projet
        response = test_client.get(f"/api/projects/{project_data['id']}/datasets", headers=headers)
        assert response.status_code == 200
        datasets = response.json()
        assert len(datasets) > 0
        assert any(d["id"] == dataset_data["id"] for d in datasets)
        
        # 5. Supprimer le projet
        response = test_client.delete(f"/api/projects/{project_data['id']}", headers=headers)
        assert response.status_code == 200
        
        # 6. Vérifier que le dataset a été supprimé en cascade
        response = test_client.get(f"/api/datasets/{dataset_data['id']}", headers=headers)
        assert response.status_code == 404

class TestFileHandlingIntegration:
    """Tests d'intégration pour la gestion des fichiers"""
    
    def test_file_upload_and_processing(self, test_client, test_user_data, test_project_data):
        """Test d'upload et de traitement de fichiers"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Créer un fichier de test temporaire
        with tempfile.NamedTemporaryFile(suffix=".sgy", delete=False) as temp_file:
            temp_file.write(b"Test SEG-Y data content")
            temp_file_path = temp_file.name
        
        try:
            # 4. Uploader le fichier
            with open(temp_file_path, "rb") as f:
                files = {"file": ("test.sgy", f, "application/octet-stream")}
                data = {
                    "name": "Test Dataset",
                    "description": "Test dataset description",
                    "data_type": "seismic",
                    "project_id": project_data["id"]
                }
                
                response = test_client.post("/api/datasets/upload", files=files, data=data, headers=headers)
                assert response.status_code == 201
                dataset_data = response.json()
                
                # 5. Vérifier que le fichier a été uploadé
                assert dataset_data["name"] == "Test Dataset"
                assert dataset_data["data_type"] == "seismic"
                assert dataset_data["file_path"] is not None
                
                # 6. Traiter le fichier uploadé
                with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_analyzer:
                    mock_instance = MagicMock()
                    mock_instance.load_data.return_value = True
                    mock_instance.preprocess_data.return_value = True
                    mock_instance.extract_attributes.return_value = {}
                    mock_instance.detect_geological_features.return_value = {}
                    mock_instance.generate_report.return_value = {"summary": "Analysis completed"}
                    mock_analyzer.return_value = mock_instance
                    
                    response = test_client.post("/api/seismic/analyze", json={
                        "file_path": dataset_data["file_path"],
                        "parameters": {}
                    }, headers=headers)
                    
                    assert response.status_code == 200
                    analysis_data = response.json()
                    assert analysis_data["status"] == "success"
        
        finally:
            # Nettoyer le fichier temporaire
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
    
    def test_file_download(self, test_client, test_user_data, test_project_data, test_dataset_data):
        """Test de téléchargement de fichiers"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Créer un dataset
        test_dataset_data["project_id"] = project_data["id"]
        response = test_client.post("/api/datasets/", json=test_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # 4. Télécharger le fichier
        response = test_client.get(f"/api/datasets/{dataset_data['id']}/download", headers=headers)
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/octet-stream"
        assert "content-disposition" in response.headers

class TestPerformanceIntegration:
    """Tests de performance d'intégration"""
    
    def test_large_dataset_handling(self, test_client, test_user_data, test_project_data):
        """Test de gestion de datasets volumineux"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Créer un projet
        response = test_client.post("/api/projects/", json=test_project_data, headers=headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # 3. Créer un dataset avec des métadonnées volumineuses
        large_dataset_data = {
            "name": "Large Dataset",
            "description": "Large dataset description",
            "data_type": "seismic",
            "file_path": "/test/data/large.sgy",
            "file_size": 100 * 1024 * 1024,  # 100 MB
            "file_format": "SEG-Y",
            "metadata": {
                "large_array": [i for i in range(10000)],
                "large_string": "x" * 10000
            },
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "dimensions": {"width": 1000, "height": 1000, "depth": 1000},
            "resolution": {"x": 25.0, "y": 25.0, "z": 4.0},
            "project_id": project_data["id"]
        }
        
        response = test_client.post("/api/datasets/", json=large_dataset_data, headers=headers)
        assert response.status_code == 201
        dataset_data = response.json()
        
        # 4. Vérifier que le dataset a été créé correctement
        assert dataset_data["name"] == "Large Dataset"
        assert dataset_data["file_size"] == 100 * 1024 * 1024
        assert len(dataset_data["metadata"]["large_array"]) == 10000
    
    def test_concurrent_user_operations(self, test_client):
        """Test d'opérations utilisateur concurrentes"""
        import threading
        import time
        
        # Créer plusieurs utilisateurs simultanément
        def create_user(user_id):
            user_data = {
                "username": f"user{user_id}",
                "email": f"user{user_id}@example.com",
                "password": "password123",
                "full_name": f"User {user_id}"
            }
            response = test_client.post("/api/auth/register", json=user_data)
            return response.status_code == 201
        
        # Créer 10 utilisateurs simultanément
        threads = []
        results = []
        
        for i in range(10):
            thread = threading.Thread(target=lambda i=i: results.append(create_user(i)))
            threads.append(thread)
            thread.start()
        
        # Attendre que tous les threads se terminent
        for thread in threads:
            thread.join()
        
        # Vérifier que tous les utilisateurs ont été créés
        assert len(results) == 10
        assert all(results)
    
    def test_database_connection_pooling(self, test_client, test_user_data):
        """Test de pooling de connexions de base de données"""
        
        # 1. Créer un utilisateur et se connecter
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
        
        # 2. Effectuer de nombreuses requêtes simultanées
        def make_request():
            response = test_client.get("/api/auth/me", headers=headers)
            return response.status_code == 200
        
        # Créer 50 threads pour faire des requêtes simultanées
        threads = []
        results = []
        
        for _ in range(50):
            thread = threading.Thread(target=lambda: results.append(make_request()))
            threads.append(thread)
            thread.start()
        
        # Attendre que tous les threads se terminent
        for thread in threads:
            thread.join()
        
        # Vérifier que toutes les requêtes ont réussi
        assert len(results) == 50
        assert all(results)
