"""
Tests pour le traitement des données
"""

import pytest
from unittest.mock import patch, MagicMock
import numpy as np
import pandas as pd
from src.data_processing.data_loader import DataLoader
from src.data_processing.data_preprocessor import DataPreprocessor
from src.data_processing.data_validator import DataValidator

class TestDataLoader:
    """Tests pour le chargeur de données"""
    
    def test_data_loader_initialization(self):
        """Test d'initialisation du chargeur de données"""
        loader = DataLoader()
        assert loader is not None
    
    def test_load_seismic_data(self):
        """Test de chargement des données sismiques"""
        loader = DataLoader()
        
        # Créer des données sismiques simulées
        mock_data = np.random.randn(100, 100, 100)  # 100 traces, 100 échantillons, 100 profondeurs
        
        with patch('numpy.load') as mock_load:
            mock_load.return_value = mock_data
            
            result = loader.load_seismic_data("/test/data/test.sgy")
            assert result is not None
            assert "data" in result
            assert "metadata" in result
            assert result["data"].shape == (100, 100, 100)
    
    def test_load_geophysical_data(self):
        """Test de chargement des données géophysiques"""
        loader = DataLoader()
        
        # Créer des données géophysiques simulées
        mock_data = pd.DataFrame({
            'x': np.random.randn(100),
            'y': np.random.randn(100),
            'magnetic': np.random.randn(100),
            'gravity': np.random.randn(100)
        })
        
        with patch('pandas.read_csv') as mock_read_csv:
            mock_read_csv.return_value = mock_data
            
            result = loader.load_geophysical_data("/test/data/test.csv")
            assert result is not None
            assert "data" in result
            assert "metadata" in result
            assert result["data"].shape == (100, 4)
    
    def test_load_satellite_data(self):
        """Test de chargement des données satellitaires"""
        loader = DataLoader()
        
        # Créer des données satellitaires simulées
        mock_data = np.random.randn(100, 100, 6)  # 100x100 pixels, 6 bandes
        
        with patch('rasterio.open') as mock_open:
            mock_dataset = MagicMock()
            mock_dataset.read.return_value = mock_data
            mock_open.return_value.__enter__.return_value = mock_dataset
            
            result = loader.load_satellite_data("/test/data/test.tif")
            assert result is not None
            assert "data" in result
            assert "metadata" in result
            assert result["data"].shape == (100, 100, 6)
    
    def test_load_text_data(self):
        """Test de chargement des données textuelles"""
        loader = DataLoader()
        
        # Créer des données textuelles simulées
        mock_data = "Test geological document content with minerals and formations."
        
        with patch('builtins.open', mock_open(read_data=mock_data)):
            result = loader.load_text_data("/test/data/test.txt")
            assert result is not None
            assert "data" in result
            assert "metadata" in result
            assert result["data"] == mock_data
    
    def test_load_multimodal_data(self):
        """Test de chargement des données multimodales"""
        loader = DataLoader()
        
        # Créer des données multimodales simulées
        mock_seismic = np.random.randn(100, 100, 100)
        mock_geophysical = pd.DataFrame({
            'x': np.random.randn(100),
            'y': np.random.randn(100),
            'magnetic': np.random.randn(100),
            'gravity': np.random.randn(100)
        })
        mock_satellite = np.random.randn(100, 100, 6)
        mock_text = "Test geological document content."
        
        with patch('numpy.load') as mock_load_seismic, \
             patch('pandas.read_csv') as mock_read_csv, \
             patch('rasterio.open') as mock_open_satellite, \
             patch('builtins.open', mock_open(read_data=mock_text)):
            
            mock_load_seismic.return_value = mock_seismic
            mock_read_csv.return_value = mock_geophysical
            mock_dataset = MagicMock()
            mock_dataset.read.return_value = mock_satellite
            mock_open_satellite.return_value.__enter__.return_value = mock_dataset
            
            result = loader.load_multimodal_data({
                "seismic": "/test/data/seismic.sgy",
                "geophysical": "/test/data/geophysical.csv",
                "satellite": "/test/data/satellite.tif",
                "text": "/test/data/text.txt"
            })
            
            assert result is not None
            assert "seismic" in result
            assert "geophysical" in result
            assert "satellite" in result
            assert "text" in result
            assert result["seismic"]["data"].shape == (100, 100, 100)
            assert result["geophysical"]["data"].shape == (100, 4)
            assert result["satellite"]["data"].shape == (100, 100, 6)
            assert result["text"]["data"] == mock_text

class TestDataPreprocessor:
    """Tests pour le prétraitement des données"""
    
    def test_data_preprocessor_initialization(self):
        """Test d'initialisation du prétraitement des données"""
        preprocessor = DataPreprocessor()
        assert preprocessor is not None
    
    def test_preprocess_seismic_data(self):
        """Test de prétraitement des données sismiques"""
        preprocessor = DataPreprocessor()
        
        # Créer des données sismiques simulées
        seismic_data = np.random.randn(100, 100, 100)
        
        result = preprocessor.preprocess_seismic_data(seismic_data)
        assert result is not None
        assert "processed_data" in result
        assert "quality_metrics" in result
        assert result["processed_data"].shape == (100, 100, 100)
        assert isinstance(result["quality_metrics"], dict)
    
    def test_preprocess_geophysical_data(self):
        """Test de prétraitement des données géophysiques"""
        preprocessor = DataPreprocessor()
        
        # Créer des données géophysiques simulées
        geophysical_data = pd.DataFrame({
            'x': np.random.randn(100),
            'y': np.random.randn(100),
            'magnetic': np.random.randn(100),
            'gravity': np.random.randn(100)
        })
        
        result = preprocessor.preprocess_geophysical_data(geophysical_data)
        assert result is not None
        assert "processed_data" in result
        assert "quality_metrics" in result
        assert result["processed_data"].shape == (100, 4)
        assert isinstance(result["quality_metrics"], dict)
    
    def test_preprocess_satellite_data(self):
        """Test de prétraitement des données satellitaires"""
        preprocessor = DataPreprocessor()
        
        # Créer des données satellitaires simulées
        satellite_data = np.random.randn(100, 100, 6)
        
        result = preprocessor.preprocess_satellite_data(satellite_data)
        assert result is not None
        assert "processed_data" in result
        assert "quality_metrics" in result
        assert result["processed_data"].shape == (100, 100, 6)
        assert isinstance(result["quality_metrics"], dict)
    
    def test_preprocess_text_data(self):
        """Test de prétraitement des données textuelles"""
        preprocessor = DataPreprocessor()
        
        # Créer des données textuelles simulées
        text_data = "Test geological document content with minerals and formations."
        
        result = preprocessor.preprocess_text_data(text_data)
        assert result is not None
        assert "processed_data" in result
        assert "quality_metrics" in result
        assert isinstance(result["processed_data"], str)
        assert isinstance(result["quality_metrics"], dict)
    
    def test_preprocess_multimodal_data(self):
        """Test de prétraitement des données multimodales"""
        preprocessor = DataPreprocessor()
        
        # Créer des données multimodales simulées
        multimodal_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": pd.DataFrame({
                'x': np.random.randn(100),
                'y': np.random.randn(100),
                'magnetic': np.random.randn(100),
                'gravity': np.random.randn(100)
            }),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content."
        }
        
        result = preprocessor.preprocess_multimodal_data(multimodal_data)
        assert result is not None
        assert "seismic" in result
        assert "geophysical" in result
        assert "satellite" in result
        assert "text" in result
        assert result["seismic"]["processed_data"].shape == (100, 100, 100)
        assert result["geophysical"]["processed_data"].shape == (100, 4)
        assert result["satellite"]["processed_data"].shape == (100, 100, 6)
        assert isinstance(result["text"]["processed_data"], str)
    
    def test_normalize_data(self):
        """Test de normalisation des données"""
        preprocessor = DataPreprocessor()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = preprocessor.normalize_data(data, method="minmax")
        assert result is not None
        assert result.shape == (100, 100)
        assert np.min(result) >= 0
        assert np.max(result) <= 1
    
    def test_filter_data(self):
        """Test de filtrage des données"""
        preprocessor = DataPreprocessor()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = preprocessor.filter_data(data, filter_type="gaussian")
        assert result is not None
        assert result.shape == (100, 100)
    
    def test_interpolate_data(self):
        """Test d'interpolation des données"""
        preprocessor = DataPreprocessor()
        
        # Créer des données simulées avec des valeurs manquantes
        data = np.random.randn(100, 100)
        data[50:60, 50:60] = np.nan
        
        result = preprocessor.interpolate_data(data, method="linear")
        assert result is not None
        assert result.shape == (100, 100)
        assert not np.any(np.isnan(result))
    
    def test_remove_outliers(self):
        """Test de suppression des valeurs aberrantes"""
        preprocessor = DataPreprocessor()
        
        # Créer des données simulées avec des valeurs aberrantes
        data = np.random.randn(100, 100)
        data[0, 0] = 1000  # Valeur aberrante
        
        result = preprocessor.remove_outliers(data, method="iqr")
        assert result is not None
        assert result.shape == (100, 100)
        assert result[0, 0] != 1000  # La valeur aberrante doit être supprimée
    
    def test_apply_transformations(self):
        """Test d'application de transformations"""
        preprocessor = DataPreprocessor()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = preprocessor.apply_transformations(data, transformations=["log", "sqrt"])
        assert result is not None
        assert result.shape == (100, 100)
    
    def test_compute_statistics(self):
        """Test de calcul des statistiques"""
        preprocessor = DataPreprocessor()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = preprocessor.compute_statistics(data)
        assert result is not None
        assert "mean" in result
        assert "std" in result
        assert "min" in result
        assert "max" in result
        assert "median" in result
        assert "q25" in result
        assert "q75" in result
        assert isinstance(result["mean"], float)
        assert isinstance(result["std"], float)
        assert isinstance(result["min"], float)
        assert isinstance(result["max"], float)
        assert isinstance(result["median"], float)
        assert isinstance(result["q25"], float)
        assert isinstance(result["q75"], float)

class TestDataValidator:
    """Tests pour le validateur de données"""
    
    def test_data_validator_initialization(self):
        """Test d'initialisation du validateur de données"""
        validator = DataValidator()
        assert validator is not None
    
    def test_validate_seismic_data(self):
        """Test de validation des données sismiques"""
        validator = DataValidator()
        
        # Créer des données sismiques simulées
        seismic_data = np.random.randn(100, 100, 100)
        
        result = validator.validate_seismic_data(seismic_data)
        assert result is not None
        assert "is_valid" in result
        assert "errors" in result
        assert "warnings" in result
        assert isinstance(result["is_valid"], bool)
        assert isinstance(result["errors"], list)
        assert isinstance(result["warnings"], list)
    
    def test_validate_geophysical_data(self):
        """Test de validation des données géophysiques"""
        validator = DataValidator()
        
        # Créer des données géophysiques simulées
        geophysical_data = pd.DataFrame({
            'x': np.random.randn(100),
            'y': np.random.randn(100),
            'magnetic': np.random.randn(100),
            'gravity': np.random.randn(100)
        })
        
        result = validator.validate_geophysical_data(geophysical_data)
        assert result is not None
        assert "is_valid" in result
        assert "errors" in result
        assert "warnings" in result
        assert isinstance(result["is_valid"], bool)
        assert isinstance(result["errors"], list)
        assert isinstance(result["warnings"], list)
    
    def test_validate_satellite_data(self):
        """Test de validation des données satellitaires"""
        validator = DataValidator()
        
        # Créer des données satellitaires simulées
        satellite_data = np.random.randn(100, 100, 6)
        
        result = validator.validate_satellite_data(satellite_data)
        assert result is not None
        assert "is_valid" in result
        assert "errors" in result
        assert "warnings" in result
        assert isinstance(result["is_valid"], bool)
        assert isinstance(result["errors"], list)
        assert isinstance(result["warnings"], list)
    
    def test_validate_text_data(self):
        """Test de validation des données textuelles"""
        validator = DataValidator()
        
        # Créer des données textuelles simulées
        text_data = "Test geological document content with minerals and formations."
        
        result = validator.validate_text_data(text_data)
        assert result is not None
        assert "is_valid" in result
        assert "errors" in result
        assert "warnings" in result
        assert isinstance(result["is_valid"], bool)
        assert isinstance(result["errors"], list)
        assert isinstance(result["warnings"], list)
    
    def test_validate_multimodal_data(self):
        """Test de validation des données multimodales"""
        validator = DataValidator()
        
        # Créer des données multimodales simulées
        multimodal_data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": pd.DataFrame({
                'x': np.random.randn(100),
                'y': np.random.randn(100),
                'magnetic': np.random.randn(100),
                'gravity': np.random.randn(100)
            }),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content."
        }
        
        result = validator.validate_multimodal_data(multimodal_data)
        assert result is not None
        assert "is_valid" in result
        assert "errors" in result
        assert "warnings" in result
        assert isinstance(result["is_valid"], bool)
        assert isinstance(result["errors"], list)
        assert isinstance(result["warnings"], list)
    
    def test_check_data_quality(self):
        """Test de vérification de la qualité des données"""
        validator = DataValidator()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = validator.check_data_quality(data)
        assert result is not None
        assert "completeness" in result
        assert "accuracy" in result
        assert "consistency" in result
        assert "timeliness" in result
        assert isinstance(result["completeness"], float)
        assert isinstance(result["accuracy"], float)
        assert isinstance(result["consistency"], float)
        assert isinstance(result["timeliness"], float)
    
    def test_check_data_integrity(self):
        """Test de vérification de l'intégrité des données"""
        validator = DataValidator()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = validator.check_data_integrity(data)
        assert result is not None
        assert "is_integrity_valid" in result
        assert "integrity_errors" in result
        assert isinstance(result["is_integrity_valid"], bool)
        assert isinstance(result["integrity_errors"], list)
    
    def test_check_data_consistency(self):
        """Test de vérification de la cohérence des données"""
        validator = DataValidator()
        
        # Créer des données simulées
        data1 = np.random.randn(100, 100)
        data2 = np.random.randn(100, 100)
        
        result = validator.check_data_consistency(data1, data2)
        assert result is not None
        assert "is_consistent" in result
        assert "consistency_errors" in result
        assert isinstance(result["is_consistent"], bool)
        assert isinstance(result["consistency_errors"], list)
    
    def test_check_data_completeness(self):
        """Test de vérification de la complétude des données"""
        validator = DataValidator()
        
        # Créer des données simulées avec des valeurs manquantes
        data = np.random.randn(100, 100)
        data[50:60, 50:60] = np.nan
        
        result = validator.check_data_completeness(data)
        assert result is not None
        assert "completeness_score" in result
        assert "missing_values" in result
        assert isinstance(result["completeness_score"], float)
        assert isinstance(result["missing_values"], int)
    
    def test_check_data_accuracy(self):
        """Test de vérification de la précision des données"""
        validator = DataValidator()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = validator.check_data_accuracy(data)
        assert result is not None
        assert "accuracy_score" in result
        assert "accuracy_errors" in result
        assert isinstance(result["accuracy_score"], float)
        assert isinstance(result["accuracy_errors"], list)
    
    def test_check_data_timeliness(self):
        """Test de vérification de la fraîcheur des données"""
        validator = DataValidator()
        
        # Créer des données simulées avec des timestamps
        data = {
            "values": np.random.randn(100, 100),
            "timestamps": np.random.randn(100)
        }
        
        result = validator.check_data_timeliness(data)
        assert result is not None
        assert "timeliness_score" in result
        assert "timeliness_errors" in result
        assert isinstance(result["timeliness_score"], float)
        assert isinstance(result["timeliness_errors"], list)
    
    def test_generate_validation_report(self):
        """Test de génération de rapport de validation"""
        validator = DataValidator()
        
        # Créer des données simulées
        data = np.random.randn(100, 100)
        
        result = validator.generate_validation_report(data)
        assert result is not None
        assert "summary" in result
        assert "findings" in result
        assert "recommendations" in result
        assert isinstance(result["summary"], str)
        assert isinstance(result["findings"], list)
        assert isinstance(result["recommendations"], list)
