"""
Tests d'API
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import json

class TestAPIEndpoints:
    """Tests pour les endpoints d'API"""
    
    def test_health_check(self, test_client):
        """Test du endpoint de santé"""
        response = test_client.get("/api/health")
        assert response.status_code == 200
        
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"
    
    def test_root_endpoint(self, test_client):
        """Test du endpoint racine"""
        response = test_client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "version" in data
    
    def test_cors_headers(self, test_client):
        """Test des en-têtes CORS"""
        response = test_client.options("/api/health")
        assert response.status_code == 200
        
        # Vérifier les en-têtes CORS
        assert "access-control-allow-origin" in response.headers
        assert "access-control-allow-methods" in response.headers
        assert "access-control-allow-headers" in response.headers

class TestSeismicAnalysisAPI:
    """Tests pour l'API d'analyse sismique"""
    
    @patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer')
    def test_seismic_analysis_endpoint(self, mock_analyzer, test_client, test_file_data):
        """Test du endpoint d'analyse sismique"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.load_data.return_value = True
        mock_instance.preprocess_data.return_value = True
        mock_instance.extract_attributes.return_value = {
            "envelope": "envelope_data.bin",
            "instantaneous_frequency": "freq_data.bin",
            "coherence": "coherence_data.bin"
        }
        mock_instance.detect_geological_features.return_value = {
            "faults": 10,
            "channels": 5,
            "reservoirs": 2
        }
        mock_instance.generate_report.return_value = {
            "summary": "Analysis completed",
            "confidence": 0.85
        }
        mock_analyzer.return_value = mock_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/seismic/analyze", json={
            "file_path": "/test/data/test.sgy",
            "parameters": {
                "threshold": 0.5,
                "use_ml": True
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_seismic_analysis_invalid_file(self, test_client):
        """Test d'analyse sismique avec un fichier invalide"""
        response = test_client.post("/api/seismic/analyze", json={
            "file_path": "/nonexistent/file.sgy",
            "parameters": {
                "threshold": 0.5,
                "use_ml": True
            }
        })
        
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
    
    def test_seismic_analysis_missing_parameters(self, test_client):
        """Test d'analyse sismique avec des paramètres manquants"""
        response = test_client.post("/api/seismic/analyze", json={
            "file_path": "/test/data/test.sgy"
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

class TestGeophysicalAnalysisAPI:
    """Tests pour l'API d'analyse géophysique"""
    
    @patch('src.multimodal_analysis.geophysical_analyzer.GeophysicalAnalyzer')
    def test_geophysical_analysis_endpoint(self, mock_analyzer, test_client):
        """Test du endpoint d'analyse géophysique"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.load_data.return_value = True
        mock_instance.process_magnetic_data.return_value = True
        mock_instance.process_gravity_data.return_value = True
        mock_instance.detect_geological_structures.return_value = {
            "anomalies": 8,
            "structures": 12
        }
        mock_instance.generate_report.return_value = {
            "summary": "Geophysical analysis completed",
            "confidence": 0.78
        }
        mock_analyzer.return_value = mock_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/geophysical/analyze", json={
            "file_path": "/test/data/test.csv",
            "data_type": "magnetic",
            "parameters": {
                "reduction_to_pole": True,
                "filter_type": "gaussian"
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_geophysical_analysis_invalid_data_type(self, test_client):
        """Test d'analyse géophysique avec un type de données invalide"""
        response = test_client.post("/api/geophysical/analyze", json={
            "file_path": "/test/data/test.csv",
            "data_type": "invalid_type",
            "parameters": {}
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

class TestSatelliteAnalysisAPI:
    """Tests pour l'API d'analyse satellitaire"""
    
    @patch('src.multimodal_analysis.satellite_analyzer.SatelliteAnalyzer')
    def test_satellite_analysis_endpoint(self, mock_analyzer, test_client):
        """Test du endpoint d'analyse satellitaire"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.load_data.return_value = True
        mock_instance.preprocess_data.return_value = True
        mock_instance.compute_spectral_indices.return_value = {
            "NDVI": "ndvi_data.tif",
            "NDWI": "ndwi_data.tif",
            "Iron Oxide": "iron_oxide_data.tif"
        }
        mock_instance.detect_geological_features.return_value = {
            "vegetation_areas": 45.2,
            "water_bodies": 12.8,
            "mineral_deposits": 8.5
        }
        mock_instance.generate_report.return_value = {
            "summary": "Satellite analysis completed",
            "confidence": 0.82
        }
        mock_analyzer.return_value = mock_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/satellite/analyze", json={
            "file_path": "/test/data/test.tif",
            "parameters": {
                "indices": ["NDVI", "NDWI", "Iron Oxide"],
                "clustering_method": "kmeans",
                "n_clusters": 5
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_satellite_analysis_invalid_file_format(self, test_client):
        """Test d'analyse satellitaire avec un format de fichier invalide"""
        response = test_client.post("/api/satellite/analyze", json={
            "file_path": "/test/data/test.txt",
            "parameters": {}
        })
        
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data

class TestTextAnalysisAPI:
    """Tests pour l'API d'analyse textuelle"""
    
    @patch('src.multimodal_analysis.text_analyzer.TextAnalyzer')
    def test_text_analysis_endpoint(self, mock_analyzer, test_client):
        """Test du endpoint d'analyse textuelle"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.load_data.return_value = True
        mock_instance.preprocess_data.return_value = True
        mock_instance.extract_geological_entities.return_value = {
            "minerals": ["quartz", "feldspar", "mica"],
            "locations": ["Paris", "Lyon", "Marseille"],
            "formations": ["Jurassique", "Crétacé", "Tertiaire"]
        }
        mock_instance.extract_geological_concepts.return_value = {
            "concepts": ["tectonique", "sédimentation", "métamorphisme"],
            "confidence": 0.75
        }
        mock_instance.generate_report.return_value = {
            "summary": "Text analysis completed",
            "confidence": 0.80
        }
        mock_analyzer.return_value = mock_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/text/analyze", json={
            "file_path": "/test/data/test.pdf",
            "parameters": {
                "language": "French",
                "extract_entities": True,
                "extract_concepts": True
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_text_analysis_unsupported_language(self, test_client):
        """Test d'analyse textuelle avec une langue non supportée"""
        response = test_client.post("/api/text/analyze", json={
            "file_path": "/test/data/test.pdf",
            "parameters": {
                "language": "unsupported_language",
                "extract_entities": True
            }
        })
        
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data

class TestMultimodalFusionAPI:
    """Tests pour l'API de fusion multimodale"""
    
    @patch('src.multimodal_analysis.multimodal_fusion.MultimodalFusion')
    def test_multimodal_fusion_endpoint(self, mock_fusion, test_client):
        """Test du endpoint de fusion multimodale"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.fuse_seismic_geophysical.return_value = {
            "fused_features": "fused_data.bin",
            "correlation_matrix": "correlation_matrix.csv"
        }
        mock_instance.fuse_satellite_text.return_value = {
            "fused_features": "fused_data.bin",
            "similarity_matrix": "similarity_matrix.csv"
        }
        mock_instance.create_complete_feature_set.return_value = {
            "complete_features": "complete_data.bin",
            "feature_names": ["feature1", "feature2", "feature3"]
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
        
        # Tester l'endpoint
        response = test_client.post("/api/multimodal/fuse", json={
            "seismic_data": "/test/data/seismic.sgy",
            "geophysical_data": "/test/data/geophysical.csv",
            "satellite_data": "/test/data/satellite.tif",
            "text_data": "/test/data/text.pdf",
            "parameters": {
                "fusion_method": "ensemble",
                "ml_model": "random_forest"
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_multimodal_fusion_missing_data(self, test_client):
        """Test de fusion multimodale avec des données manquantes"""
        response = test_client.post("/api/multimodal/fuse", json={
            "seismic_data": "/test/data/seismic.sgy",
            "parameters": {}
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

class Test3DModelingAPI:
    """Tests pour l'API de modélisation 3D"""
    
    @patch('src.modeling_3d.subsurface_modeler.SubsurfaceModeler')
    def test_3d_modeling_endpoint(self, mock_modeler, test_client):
        """Test du endpoint de modélisation 3D"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.create_3d_grid.return_value = {
            "grid": "3d_grid.bin",
            "dimensions": {"width": 1000, "height": 1000, "depth": 1000}
        }
        mock_instance.interpolate_data.return_value = {
            "interpolated_data": "interpolated_data.bin",
            "quality_metrics": {"rmse": 0.1, "r2": 0.95}
        }
        mock_instance.create_geological_model.return_value = {
            "model": "geological_model.bin",
            "units": ["sandstone", "shale", "limestone"]
        }
        mock_instance.predict_mineral_potential.return_value = {
            "potential_map": "potential_map.bin",
            "high_potential_areas": 5
        }
        mock_instance.visualize_3d_model.return_value = {
            "images": ["model_view1.png", "model_view2.png"],
            "videos": ["model_animation.mp4"]
        }
        mock_modeler.return_value = mock_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/3d/model", json={
            "seismic_data": "/test/data/seismic.sgy",
            "geophysical_data": "/test/data/geophysical.csv",
            "parameters": {
                "grid_resolution": 25.0,
                "interpolation_method": "kriging",
                "model_type": "geological"
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_3d_modeling_invalid_parameters(self, test_client):
        """Test de modélisation 3D avec des paramètres invalides"""
        response = test_client.post("/api/3d/model", json={
            "seismic_data": "/test/data/seismic.sgy",
            "parameters": {
                "grid_resolution": -25.0,  # Résolution négative
                "interpolation_method": "invalid_method"
            }
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

class TestDrillingOptimizationAPI:
    """Tests pour l'API d'optimisation de forage"""
    
    @patch('src.modeling_3d.drilling_optimizer.DrillingOptimizer')
    def test_drilling_optimization_endpoint(self, mock_optimizer, test_client):
        """Test du endpoint d'optimisation de forage"""
        # Configurer le mock
        mock_instance = MagicMock()
        mock_instance.set_drilling_costs.return_value = True
        mock_instance.evaluate_drilling_locations.return_value = {
            "locations": [
                {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000},
                {"lat": 48.8600, "lng": 2.3600, "score": 0.75, "cost": 2000000}
            ],
            "best_location": {"lat": 48.8566, "lng": 2.3522, "score": 0.85}
        }
        mock_instance.optimize_locations.return_value = {
            "optimized_locations": [
                {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000}
            ],
            "optimization_score": 0.85,
            "total_cost": 2500000
        }
        mock_instance.analyze_drilling_risk.return_value = {
            "risk_scores": [0.3, 0.4, 0.2],
            "risk_factors": ["Faille proche", "Profondeur importante"],
            "overall_risk": 0.3
        }
        mock_optimizer.return_value = mock_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/drilling/optimize", json={
            "locations": [
                {"lat": 48.8566, "lng": 2.3522, "depth": 1000.0},
                {"lat": 48.8600, "lng": 2.3600, "depth": 1200.0}
            ],
            "constraints": {
                "max_cost": 5000000.0,
                "max_risk": 0.5,
                "min_score": 0.6
            },
            "parameters": {
                "optimization_method": "genetic_algorithm",
                "population_size": 100,
                "generations": 50
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "results" in data
        assert data["status"] == "success"
    
    def test_drilling_optimization_invalid_constraints(self, test_client):
        """Test d'optimisation de forage avec des contraintes invalides"""
        response = test_client.post("/api/drilling/optimize", json={
            "locations": [
                {"lat": 48.8566, "lng": 2.3522, "depth": 1000.0}
            ],
            "constraints": {
                "max_cost": -1000000.0,  # Coût négatif
                "max_risk": 1.5,  # Risque > 1
                "min_score": -0.5  # Score négatif
            }
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

class TestReportsAPI:
    """Tests pour l'API de rapports"""
    
    @patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer')
    @patch('src.multimodal_analysis.geophysical_analyzer.GeophysicalAnalyzer')
    @patch('src.multimodal_analysis.satellite_analyzer.SatelliteAnalyzer')
    @patch('src.multimodal_analysis.text_analyzer.TextAnalyzer')
    def test_multimodal_report_endpoint(self, mock_text, mock_satellite, mock_geophysical, mock_seismic, test_client):
        """Test du endpoint de rapport multimodale"""
        # Configurer les mocks
        mock_seismic_instance = MagicMock()
        mock_seismic_instance.generate_report.return_value = {
            "summary": "Seismic analysis completed",
            "findings": ["Faults detected", "Channels identified"]
        }
        mock_seismic.return_value = mock_seismic_instance
        
        mock_geophysical_instance = MagicMock()
        mock_geophysical_instance.generate_report.return_value = {
            "summary": "Geophysical analysis completed",
            "findings": ["Magnetic anomalies detected", "Gravity variations identified"]
        }
        mock_geophysical.return_value = mock_geophysical_instance
        
        mock_satellite_instance = MagicMock()
        mock_satellite_instance.generate_report.return_value = {
            "summary": "Satellite analysis completed",
            "findings": ["Vegetation areas mapped", "Mineral deposits identified"]
        }
        mock_satellite.return_value = mock_satellite_instance
        
        mock_text_instance = MagicMock()
        mock_text_instance.generate_report.return_value = {
            "summary": "Text analysis completed",
            "findings": ["Geological entities extracted", "Concepts identified"]
        }
        mock_text.return_value = mock_text_instance
        
        # Tester l'endpoint
        response = test_client.post("/api/reports/multimodal", json={
            "seismic_data": "/test/data/seismic.sgy",
            "geophysical_data": "/test/data/geophysical.csv",
            "satellite_data": "/test/data/satellite.tif",
            "text_data": "/test/data/text.pdf",
            "parameters": {
                "include_charts": True,
                "include_maps": True,
                "format": "PDF"
            }
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "report" in data
        assert data["status"] == "success"
    
    def test_multimodal_report_missing_data(self, test_client):
        """Test de rapport multimodale avec des données manquantes"""
        response = test_client.post("/api/reports/multimodal", json={
            "seismic_data": "/test/data/seismic.sgy",
            "parameters": {}
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

class TestErrorHandling:
    """Tests pour la gestion des erreurs"""
    
    def test_internal_server_error(self, test_client):
        """Test de gestion d'erreur serveur interne"""
        with patch('src.multimodal_analysis.seismic_analyzer.SeismicAnalyzer') as mock_analyzer:
            mock_analyzer.side_effect = Exception("Internal error")
            
            response = test_client.post("/api/seismic/analyze", json={
                "file_path": "/test/data/test.sgy",
                "parameters": {}
            })
            
            assert response.status_code == 500
            data = response.json()
            assert "detail" in data
    
    def test_validation_error(self, test_client):
        """Test de gestion d'erreur de validation"""
        response = test_client.post("/api/seismic/analyze", json={
            "file_path": 123,  # Type invalide
            "parameters": "invalid"  # Type invalide
        })
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    def test_not_found_error(self, test_client):
        """Test de gestion d'erreur 404"""
        response = test_client.get("/api/nonexistent/endpoint")
        
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data

class TestAPIPerformance:
    """Tests de performance de l'API"""
    
    def test_response_time(self, test_client):
        """Test du temps de réponse"""
        import time
        
        start_time = time.time()
        response = test_client.get("/api/health")
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response_time < 1.0  # Moins d'une seconde
        assert response.status_code == 200
    
    def test_concurrent_requests(self, test_client):
        """Test de requêtes concurrentes"""
        import threading
        import time
        
        results = []
        
        def make_request():
            response = test_client.get("/api/health")
            results.append(response.status_code)
        
        # Créer 10 threads pour faire des requêtes simultanées
        threads = []
        for _ in range(10):
            thread = threading.Thread(target=make_request)
            threads.append(thread)
            thread.start()
        
        # Attendre que tous les threads se terminent
        for thread in threads:
            thread.join()
        
        # Vérifier que toutes les requêtes ont réussi
        assert len(results) == 10
        assert all(status == 200 for status in results)
    
    def test_large_payload_handling(self, test_client):
        """Test de gestion de payloads volumineux"""
        # Créer un payload volumineux
        large_data = {
            "file_path": "/test/data/large.sgy",
            "parameters": {
                "threshold": 0.5,
                "use_ml": True,
                "large_array": [i for i in range(10000)]  # 10k éléments
            }
        }
        
        response = test_client.post("/api/seismic/analyze", json=large_data)
        
        # L'API doit gérer les payloads volumineux
        assert response.status_code in [200, 413, 422]  # 413 = Payload Too Large
