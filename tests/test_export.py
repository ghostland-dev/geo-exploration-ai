"""
Tests pour l'export
"""

import pytest
from unittest.mock import patch, MagicMock
import tempfile
import os
import numpy as np
import pandas as pd
from src.export.export_manager import ExportManager
from src.export.pdf_exporter import PDFExporter
from src.export.image_exporter import ImageExporter
from src.export.data_exporter import DataExporter

class TestExportManager:
    """Tests pour le gestionnaire d'export"""
    
    def test_export_manager_initialization(self):
        """Test d'initialisation du gestionnaire d'export"""
        export_manager = ExportManager()
        assert export_manager is not None
    
    def test_export_to_pdf(self):
        """Test d'export vers PDF"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "charts": ["chart1.png", "chart2.png"],
            "tables": [{"headers": ["A", "B"], "rows": [["1", "2"], ["3", "4"]]}]
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_to_image(self):
        """Test d'export vers image"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Chart",
            "content": "Test content",
            "chart_type": "line"
        }
        
        with patch('src.export.image_exporter.ImageExporter') as mock_image_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.png", "size": 512000}
            mock_image_exporter.return_value = mock_instance
            
            result = export_manager.export_to_image(data, "/test/output.png", format="PNG")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.png"
            assert result["size"] == 512000
    
    def test_export_to_data(self):
        """Test d'export vers données"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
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
        
        with patch('src.export.data_exporter.DataExporter') as mock_data_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.csv", "size": 256000}
            mock_data_exporter.return_value = mock_instance
            
            result = export_manager.export_to_data(data, "/test/output.csv", format="CSV")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.csv"
            assert result["size"] == 256000
    
    def test_export_multimodal(self):
        """Test d'export multimodale"""
        export_manager = ExportManager()
        
        # Créer des données multimodales simulées
        data = {
            "seismic": np.random.randn(100, 100, 100),
            "geophysical": pd.DataFrame({
                'x': np.random.randn(100),
                'y': np.random.randn(100),
                'magnetic': np.random.randn(100),
                'gravity': np.random.randn(100)
            }),
            "satellite": np.random.randn(100, 100, 6),
            "text": "Test geological document content.",
            "analysis_results": {
                "faults": 10,
                "channels": 5,
                "reservoirs": 2
            }
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter, \
             patch('src.export.image_exporter.ImageExporter') as mock_image_exporter, \
             patch('src.export.data_exporter.DataExporter') as mock_data_exporter:
            
            mock_pdf_instance = MagicMock()
            mock_pdf_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_pdf_instance
            
            mock_image_instance = MagicMock()
            mock_image_instance.export.return_value = {"file_path": "/test/output.png", "size": 512000}
            mock_image_exporter.return_value = mock_image_instance
            
            mock_data_instance = MagicMock()
            mock_data_instance.export.return_value = {"file_path": "/test/output.csv", "size": 256000}
            mock_data_exporter.return_value = mock_data_instance
            
            result = export_manager.export_multimodal(data, "/test/output", formats=["PDF", "PNG", "CSV"])
            assert result is not None
            assert "pdf" in result
            assert "png" in result
            assert "csv" in result
            assert result["pdf"]["file_path"] == "/test/output.pdf"
            assert result["png"]["file_path"] == "/test/output.png"
            assert result["csv"]["file_path"] == "/test/output.csv"
    
    def test_export_with_metadata(self):
        """Test d'export avec métadonnées"""
        export_manager = ExportManager()
        
        # Créer des données simulées avec métadonnées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "metadata": {
                "author": "Test Author",
                "date": "2024-01-01",
                "version": "1.0",
                "description": "Test report description"
            }
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", include_metadata=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_quality_settings(self):
        """Test d'export avec paramètres de qualité"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", quality="high")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_page_settings(self):
        """Test d'export avec paramètres de page"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", page_size="A4", orientation="portrait")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_compression(self):
        """Test d'export avec compression"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 512000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", compress=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 512000
    
    def test_export_with_password(self):
        """Test d'export avec mot de passe"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", password="testpassword")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_watermark(self):
        """Test d'export avec filigrane"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", watermark="CONFIDENTIAL")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_header_footer(self):
        """Test d'export avec en-tête et pied de page"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", 
                                                header="Test Header", 
                                                footer="Test Footer")
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_custom_styles(self):
        """Test d'export avec styles personnalisés"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", 
                                                custom_styles={"font": "Arial", "size": 12})
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_toc(self):
        """Test d'export avec table des matières"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "sections": [
                {"title": "Section 1", "content": "Content 1"},
                {"title": "Section 2", "content": "Content 2"}
            ]
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", include_toc=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_bookmarks(self):
        """Test d'export avec signets"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "sections": [
                {"title": "Section 1", "content": "Content 1"},
                {"title": "Section 2", "content": "Content 2"}
            ]
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", include_bookmarks=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_annotations(self):
        """Test d'export avec annotations"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "annotations": [
                {"type": "note", "text": "Test note", "position": [100, 100]},
                {"type": "highlight", "text": "Test highlight", "position": [200, 200]}
            ]
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", include_annotations=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_forms(self):
        """Test d'export avec formulaires"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "forms": [
                {"type": "text", "name": "field1", "label": "Field 1", "value": "Test value"},
                {"type": "checkbox", "name": "field2", "label": "Field 2", "checked": True}
            ]
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", include_forms=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_links(self):
        """Test d'export avec liens"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content",
            "links": [
                {"text": "Test link", "url": "https://example.com", "position": [100, 100]},
                {"text": "Another link", "url": "https://test.com", "position": [200, 200]}
            ]
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", include_links=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_metadata_validation(self):
        """Test d'export avec validation des métadonnées"""
        export_manager = ExportManager()
        
        # Créer des données simulées avec métadonnées invalides
        data = {
            "title": "Test Report",
            "content": "Test content",
            "metadata": {
                "author": "",  # Auteur vide
                "date": "invalid_date",  # Date invalide
                "version": "invalid_version"  # Version invalide
            }
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", validate_metadata=True)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
    
    def test_export_with_error_handling(self):
        """Test d'export avec gestion d'erreurs"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.side_effect = Exception("Export error")
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf")
            assert result is not None
            assert "error" in result
            assert result["error"] == "Export error"
    
    def test_export_with_progress_callback(self):
        """Test d'export avec callback de progression"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        progress_callback = MagicMock()
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", progress_callback=progress_callback)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000
            # Vérifier que le callback a été appelé
            progress_callback.assert_called()
    
    def test_export_with_custom_config(self):
        """Test d'export avec configuration personnalisée"""
        export_manager = ExportManager()
        
        # Créer des données simulées
        data = {
            "title": "Test Report",
            "content": "Test content"
        }
        
        custom_config = {
            "page_size": "A4",
            "orientation": "portrait",
            "quality": "high",
            "compress": True,
            "include_metadata": True,
            "include_toc": True,
            "include_bookmarks": True,
            "include_annotations": True,
            "include_forms": True,
            "include_links": True,
            "validate_metadata": True
        }
        
        with patch('src.export.pdf_exporter.PDFExporter') as mock_pdf_exporter:
            mock_instance = MagicMock()
            mock_instance.export.return_value = {"file_path": "/test/output.pdf", "size": 1024000}
            mock_pdf_exporter.return_value = mock_instance
            
            result = export_manager.export_to_pdf(data, "/test/output.pdf", **custom_config)
            assert result is not None
            assert "file_path" in result
            assert "size" in result
            assert result["file_path"] == "/test/output.pdf"
            assert result["size"] == 1024000