"""
Tests pour la modélisation 3D
"""

import pytest
from unittest.mock import patch, MagicMock
import numpy as np
from src.modeling_3d.subsurface_modeler import SubsurfaceModeler
from src.modeling_3d.drilling_optimizer import DrillingOptimizer

class TestSubsurfaceModeler:
    """Tests pour le modélisateur de sous-sol"""
    
    def test_subsurface_modeler_initialization(self):
        """Test d'initialisation du modélisateur de sous-sol"""
        modeler = SubsurfaceModeler()
        assert modeler is not None
    
    def test_create_3d_grid(self):
        """Test de création de grille 3D"""
        modeler = SubsurfaceModeler()
        
        # Paramètres de grille
        grid_params = {
            "x_min": 0.0,
            "x_max": 1000.0,
            "y_min": 0.0,
            "y_max": 1000.0,
            "z_min": 0.0,
            "z_max": 1000.0,
            "resolution": 25.0
        }
        
        result = modeler.create_3d_grid(grid_params)
        assert result is not None
        assert "grid" in result
        assert "dimensions" in result
        assert isinstance(result["grid"], np.ndarray)
        assert isinstance(result["dimensions"], dict)
        assert result["dimensions"]["width"] == 1000.0
        assert result["dimensions"]["height"] == 1000.0
        assert result["dimensions"]["depth"] == 1000.0
    
    def test_interpolate_seismic_data(self):
        """Test d'interpolation des données sismiques"""
        modeler = SubsurfaceModeler()
        
        # Créer une grille 3D
        grid_params = {
            "x_min": 0.0,
            "x_max": 1000.0,
            "y_min": 0.0,
            "y_max": 1000.0,
            "z_min": 0.0,
            "z_max": 1000.0,
            "resolution": 25.0
        }
        modeler.create_3d_grid(grid_params)
        
        # Créer des données sismiques simulées
        seismic_data = {
            "traces": np.random.randn(100, 100, 100),
            "coordinates": np.random.randn(100, 100, 3)
        }
        
        result = modeler.interpolate_seismic_data(seismic_data)
        assert result is not None
        assert "interpolated_data" in result
        assert "quality_metrics" in result
        assert isinstance(result["interpolated_data"], np.ndarray)
        assert isinstance(result["quality_metrics"], dict)
        assert "rmse" in result["quality_metrics"]
        assert "r2" in result["quality_metrics"]
    
    def test_interpolate_geophysical_data(self):
        """Test d'interpolation des données géophysiques"""
        modeler = SubsurfaceModeler()
        
        # Créer une grille 3D
        grid_params = {
            "x_min": 0.0,
            "x_max": 1000.0,
            "y_min": 0.0,
            "y_max": 1000.0,
            "z_min": 0.0,
            "z_max": 1000.0,
            "resolution": 25.0
        }
        modeler.create_3d_grid(grid_params)
        
        # Créer des données géophysiques simulées
        geophysical_data = {
            "magnetic": np.random.randn(100, 100),
            "gravity": np.random.randn(100, 100),
            "coordinates": np.random.randn(100, 100, 2)
        }
        
        result = modeler.interpolate_geophysical_data(geophysical_data)
        assert result is not None
        assert "interpolated_data" in result
        assert "quality_metrics" in result
        assert isinstance(result["interpolated_data"], np.ndarray)
        assert isinstance(result["quality_metrics"], dict)
        assert "rmse" in result["quality_metrics"]
        assert "r2" in result["quality_metrics"]
    
    def test_create_geological_model(self):
        """Test de création de modèle géologique"""
        modeler = SubsurfaceModeler()
        
        # Créer une grille 3D
        grid_params = {
            "x_min": 0.0,
            "x_max": 1000.0,
            "y_min": 0.0,
            "y_max": 1000.0,
            "z_min": 0.0,
            "z_max": 1000.0,
            "resolution": 25.0
        }
        modeler.create_3d_grid(grid_params)
        
        # Créer des données interpolées simulées
        interpolated_data = {
            "seismic": np.random.randn(40, 40, 40),
            "geophysical": np.random.randn(40, 40, 40)
        }
        
        result = modeler.create_geological_model(interpolated_data)
        assert result is not None
        assert "model" in result
        assert "units" in result
        assert "properties" in result
        assert isinstance(result["model"], np.ndarray)
        assert isinstance(result["units"], list)
        assert isinstance(result["properties"], dict)
        assert "lithology" in result["properties"]
        assert "age" in result["properties"]
        assert "mineralization" in result["properties"]
    
    def test_predict_mineral_potential(self):
        """Test de prédiction du potentiel minéral"""
        modeler = SubsurfaceModeler()
        
        # Créer un modèle géologique simulé
        geological_model = {
            "lithology": np.random.randint(0, 5, (40, 40, 40)),
            "age": np.random.randint(0, 10, (40, 40, 40)),
            "mineralization": np.random.randn(40, 40, 40)
        }
        
        result = modeler.predict_mineral_potential(geological_model)
        assert result is not None
        assert "potential_map" in result
        assert "high_potential_areas" in result
        assert "confidence" in result
        assert isinstance(result["potential_map"], np.ndarray)
        assert isinstance(result["high_potential_areas"], int)
        assert isinstance(result["confidence"], float)
    
    def test_predict_oil_potential(self):
        """Test de prédiction du potentiel pétrolier"""
        modeler = SubsurfaceModeler()
        
        # Créer un modèle géologique simulé
        geological_model = {
            "lithology": np.random.randint(0, 5, (40, 40, 40)),
            "age": np.random.randint(0, 10, (40, 40, 40)),
            "mineralization": np.random.randn(40, 40, 40)
        }
        
        result = modeler.predict_oil_potential(geological_model)
        assert result is not None
        assert "potential_map" in result
        assert "high_potential_areas" in result
        assert "confidence" in result
        assert isinstance(result["potential_map"], np.ndarray)
        assert isinstance(result["high_potential_areas"], int)
        assert isinstance(result["confidence"], float)
    
    def test_visualize_3d_model(self):
        """Test de visualisation du modèle 3D"""
        modeler = SubsurfaceModeler()
        
        # Créer un modèle 3D simulé
        model_3d = {
            "vertices": np.random.randn(1000, 3),
            "faces": np.random.randint(0, 1000, (500, 3)),
            "properties": {
                "velocity": np.random.randn(1000),
                "density": np.random.randn(1000)
            }
        }
        
        result = modeler.visualize_3d_model(model_3d)
        assert result is not None
        assert "images" in result
        assert "videos" in result
        assert isinstance(result["images"], list)
        assert isinstance(result["videos"], list)
    
    def test_export_model(self):
        """Test d'export du modèle"""
        modeler = SubsurfaceModeler()
        
        # Créer un modèle 3D simulé
        model_3d = {
            "vertices": np.random.randn(1000, 3),
            "faces": np.random.randint(0, 1000, (500, 3)),
            "properties": {
                "velocity": np.random.randn(1000),
                "density": np.random.randn(1000)
            }
        }
        
        result = modeler.export_model(model_3d, format="obj")
        assert result is not None
        assert "file_path" in result
        assert "format" in result
        assert isinstance(result["file_path"], str)
        assert result["format"] == "obj"
    
    def test_generate_report(self):
        """Test de génération de rapport"""
        modeler = SubsurfaceModeler()
        
        # Créer un modèle 3D simulé
        model_3d = {
            "vertices": np.random.randn(1000, 3),
            "faces": np.random.randint(0, 1000, (500, 3)),
            "properties": {
                "velocity": np.random.randn(1000),
                "density": np.random.randn(1000)
            }
        }
        
        result = modeler.generate_report(model_3d)
        assert result is not None
        assert "summary" in result
        assert "findings" in result
        assert "recommendations" in result
        assert isinstance(result["summary"], str)
        assert isinstance(result["findings"], list)
        assert isinstance(result["recommendations"], list)

class TestDrillingOptimizer:
    """Tests pour l'optimiseur de forage"""
    
    def test_drilling_optimizer_initialization(self):
        """Test d'initialisation de l'optimiseur de forage"""
        optimizer = DrillingOptimizer()
        assert optimizer is not None
    
    def test_set_drilling_costs(self):
        """Test de définition des coûts de forage"""
        optimizer = DrillingOptimizer()
        
        costs = {
            "base_cost": 1000000.0,
            "depth_cost": 100.0,
            "location_cost": 50000.0,
            "equipment_cost": 200000.0
        }
        
        result = optimizer.set_drilling_costs(costs)
        assert result is True
        assert optimizer.drilling_costs == costs
    
    def test_calculate_drilling_cost(self):
        """Test de calcul du coût de forage"""
        optimizer = DrillingOptimizer()
        
        # Définir les coûts
        costs = {
            "base_cost": 1000000.0,
            "depth_cost": 100.0,
            "location_cost": 50000.0,
            "equipment_cost": 200000.0
        }
        optimizer.set_drilling_costs(costs)
        
        # Paramètres de forage
        drilling_params = {
            "depth": 1000.0,
            "location": {"lat": 48.8566, "lng": 2.3522},
            "equipment_type": "standard"
        }
        
        result = optimizer.calculate_drilling_cost(drilling_params)
        assert result is not None
        assert isinstance(result, float)
        assert result > 0
    
    def test_evaluate_drilling_location(self):
        """Test d'évaluation d'emplacement de forage"""
        optimizer = DrillingOptimizer()
        
        # Créer des données géologiques simulées
        geological_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": np.random.randn(100, 100, 100),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content"
        }
        
        # Paramètres d'emplacement
        location_params = {
            "lat": 48.8566,
            "lng": 2.3522,
            "depth": 1000.0
        }
        
        result = optimizer.evaluate_drilling_location(geological_data, location_params)
        assert result is not None
        assert "geological_score" in result
        assert "reservoir_properties" in result
        assert "mineral_potential" in result
        assert "oil_potential" in result
        assert isinstance(result["geological_score"], float)
        assert isinstance(result["reservoir_properties"], dict)
        assert isinstance(result["mineral_potential"], float)
        assert isinstance(result["oil_potential"], float)
    
    def test_optimize_locations_genetic_algorithm(self):
        """Test d'optimisation d'emplacements avec algorithme génétique"""
        optimizer = DrillingOptimizer()
        
        # Créer des données géologiques simulées
        geological_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": np.random.randn(100, 100, 100),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content"
        }
        
        # Paramètres d'optimisation
        optimization_params = {
            "method": "genetic_algorithm",
            "population_size": 100,
            "generations": 50,
            "mutation_rate": 0.1,
            "crossover_rate": 0.8
        }
        
        result = optimizer.optimize_locations(geological_data, optimization_params)
        assert result is not None
        assert "optimized_locations" in result
        assert "optimization_score" in result
        assert "total_cost" in result
        assert isinstance(result["optimized_locations"], list)
        assert isinstance(result["optimization_score"], float)
        assert isinstance(result["total_cost"], float)
    
    def test_optimize_locations_kmeans(self):
        """Test d'optimisation d'emplacements avec K-means"""
        optimizer = DrillingOptimizer()
        
        # Créer des données géologiques simulées
        geological_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": np.random.randn(100, 100, 100),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content"
        }
        
        # Paramètres d'optimisation
        optimization_params = {
            "method": "kmeans",
            "n_clusters": 10,
            "max_iterations": 100
        }
        
        result = optimizer.optimize_locations(geological_data, optimization_params)
        assert result is not None
        assert "optimized_locations" in result
        assert "optimization_score" in result
        assert "total_cost" in result
        assert isinstance(result["optimized_locations"], list)
        assert isinstance(result["optimization_score"], float)
        assert isinstance(result["total_cost"], float)
    
    def test_optimize_locations_random_sampling(self):
        """Test d'optimisation d'emplacements avec échantillonnage aléatoire"""
        optimizer = DrillingOptimizer()
        
        # Créer des données géologiques simulées
        geological_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": np.random.randn(100, 100, 100),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content"
        }
        
        # Paramètres d'optimisation
        optimization_params = {
            "method": "random_sampling",
            "n_samples": 1000,
            "n_best": 10
        }
        
        result = optimizer.optimize_locations(geological_data, optimization_params)
        assert result is not None
        assert "optimized_locations" in result
        assert "optimization_score" in result
        assert "total_cost" in result
        assert isinstance(result["optimized_locations"], list)
        assert isinstance(result["optimization_score"], float)
        assert isinstance(result["total_cost"], float)
    
    def test_analyze_drilling_risk(self):
        """Test d'analyse des risques de forage"""
        optimizer = DrillingOptimizer()
        
        # Créer des données géologiques simulées
        geological_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": np.random.randn(100, 100, 100),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content"
        }
        
        # Paramètres d'emplacement
        location_params = {
            "lat": 48.8566,
            "lng": 2.3522,
            "depth": 1000.0
        }
        
        result = optimizer.analyze_drilling_risk(geological_data, location_params)
        assert result is not None
        assert "risk_scores" in result
        assert "risk_factors" in result
        assert "overall_risk" in result
        assert isinstance(result["risk_scores"], list)
        assert isinstance(result["risk_factors"], list)
        assert isinstance(result["overall_risk"], float)
    
    def test_visualize_optimization_results(self):
        """Test de visualisation des résultats d'optimisation"""
        optimizer = DrillingOptimizer()
        
        # Créer des résultats d'optimisation simulés
        optimization_results = {
            "optimized_locations": [
                {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000},
                {"lat": 48.8600, "lng": 2.3600, "score": 0.75, "cost": 2000000}
            ],
            "optimization_score": 0.85,
            "total_cost": 4500000
        }
        
        result = optimizer.visualize_optimization_results(optimization_results)
        assert result is not None
        assert "images" in result
        assert "maps" in result
        assert "charts" in result
        assert isinstance(result["images"], list)
        assert isinstance(result["maps"], list)
        assert isinstance(result["charts"], list)
    
    def test_generate_optimization_report(self):
        """Test de génération de rapport d'optimisation"""
        optimizer = DrillingOptimizer()
        
        # Créer des résultats d'optimisation simulés
        optimization_results = {
            "optimized_locations": [
                {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000},
                {"lat": 48.8600, "lng": 2.3600, "score": 0.75, "cost": 2000000}
            ],
            "optimization_score": 0.85,
            "total_cost": 4500000
        }
        
        result = optimizer.generate_optimization_report(optimization_results)
        assert result is not None
        assert "summary" in result
        assert "findings" in result
        assert "recommendations" in result
        assert isinstance(result["summary"], str)
        assert isinstance(result["findings"], list)
        assert isinstance(result["recommendations"], list)
    
    def test_export_optimization_results(self):
        """Test d'export des résultats d'optimisation"""
        optimizer = DrillingOptimizer()
        
        # Créer des résultats d'optimisation simulés
        optimization_results = {
            "optimized_locations": [
                {"lat": 48.8566, "lng": 2.3522, "score": 0.85, "cost": 2500000},
                {"lat": 48.8600, "lng": 2.3600, "score": 0.75, "cost": 2000000}
            ],
            "optimization_score": 0.85,
            "total_cost": 4500000
        }
        
        result = optimizer.export_optimization_results(optimization_results, format="csv")
        assert result is not None
        assert "file_path" in result
        assert "format" in result
        assert isinstance(result["file_path"], str)
        assert result["format"] == "csv"
