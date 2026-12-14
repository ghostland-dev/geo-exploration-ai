#!/usr/bin/env python3
"""
Script de test pour vérifier l'installation du système d'exploration géologique
"""

import sys
import os
import traceback
from pathlib import Path

def test_imports():
    """Teste l'importation des modules principaux"""
    print("🔍 Test des imports...")
    
    try:
        # Test des modules de base
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt
        print("  ✅ Modules de base (numpy, pandas, matplotlib)")
        
        # Test des modules de visualisation
        import plotly.graph_objects as go
        import pyvista as pv
        print("  ✅ Modules de visualisation (plotly, pyvista)")
        
        # Test des modules de machine learning
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.preprocessing import StandardScaler
        print("  ✅ Modules de machine learning (sklearn)")
        
        # Test des modules géospatiaux
        import rasterio
        import geopandas as gpd
        print("  ✅ Modules géospatiaux (rasterio, geopandas)")
        
        # Test des modules sismiques
        import obspy
        import segyio
        print("  ✅ Modules sismiques (obspy, segyio)")
        
        return True
        
    except ImportError as e:
        print(f"  ❌ Erreur d'import: {e}")
        return False

def test_project_modules():
    """Teste l'importation des modules du projet"""
    print("\n🔍 Test des modules du projet...")
    
    try:
        # Ajouter le chemin du projet
        project_root = Path(__file__).parent
        sys.path.append(str(project_root))
        
        # Test des modules d'analyse multimodale
        from src.multimodal_analysis import (
            SeismicAnalyzer, GeophysicalAnalyzer, SatelliteAnalyzer,
            TextAnalyzer, MultimodalFusion
        )
        print("  ✅ Modules d'analyse multimodale")
        
        # Test des modules de modélisation 3D
        from src.modeling_3d import (
            SubsurfaceModeler, DrillingOptimizer
        )
        print("  ✅ Modules de modélisation 3D")
        
        # Test des modules de visualisation
        from src.visualization import create_streamlit_app
        print("  ✅ Modules de visualisation")
        
        return True
        
    except ImportError as e:
        print(f"  ❌ Erreur d'import du projet: {e}")
        traceback.print_exc()
        return False

def test_basic_functionality():
    """Teste les fonctionnalités de base"""
    print("\n🔍 Test des fonctionnalités de base...")
    
    try:
        from src.multimodal_analysis import SeismicAnalyzer
        from src.modeling_3d import SubsurfaceModeler
        
        # Test de l'analyseur sismique
        seismic_analyzer = SeismicAnalyzer()
        print("  ✅ Analyseur sismique créé")
        
        # Test du modélisateur 3D
        modeler = SubsurfaceModeler()
        print("  ✅ Modélisateur 3D créé")
        
        # Test de création de grille 3D
        bounds = (0, 100, 0, 100, -50, 0)
        grid_coords = modeler.create_3d_grid(bounds)
        print(f"  ✅ Grille 3D créée: {grid_coords.shape[0]} points")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Erreur de fonctionnalité: {e}")
        traceback.print_exc()
        return False

def test_streamlit_app():
    """Teste l'application Streamlit"""
    print("\n🔍 Test de l'application Streamlit...")
    
    try:
        import streamlit as st
        print(f"  ✅ Streamlit {st.__version__} disponible")
        
        # Vérifier que le fichier app.py existe
        app_file = Path(__file__).parent / "app.py"
        if app_file.exists():
            print("  ✅ Fichier app.py trouvé")
        else:
            print("  ❌ Fichier app.py non trouvé")
            return False
        
        return True
        
    except ImportError:
        print("  ❌ Streamlit non installé")
        return False
    except Exception as e:
        print(f"  ❌ Erreur Streamlit: {e}")
        return False

def test_demo_script():
    """Teste le script de démonstration"""
    print("\n🔍 Test du script de démonstration...")
    
    try:
        demo_file = Path(__file__).parent / "examples" / "demo_complete.py"
        if demo_file.exists():
            print("  ✅ Script de démonstration trouvé")
            
            # Test d'import du script
            import importlib.util
            spec = importlib.util.spec_from_file_location("demo", demo_file)
            demo_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(demo_module)
            print("  ✅ Script de démonstration importé avec succès")
            
            return True
        else:
            print("  ❌ Script de démonstration non trouvé")
            return False
            
    except Exception as e:
        print(f"  ❌ Erreur du script de démonstration: {e}")
        traceback.print_exc()
        return False

def main():
    """Fonction principale de test"""
    print("🚀 Test d'installation du Système d'Exploration Géologique IA")
    print("=" * 70)
    
    tests = [
        ("Imports de base", test_imports),
        ("Modules du projet", test_project_modules),
        ("Fonctionnalités de base", test_basic_functionality),
        ("Application Streamlit", test_streamlit_app),
        ("Script de démonstration", test_demo_script)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  ❌ Erreur inattendue dans {test_name}: {e}")
            results.append((test_name, False))
    
    # Résumé des résultats
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DES TESTS")
    print("=" * 70)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSÉ" if result else "❌ ÉCHOUÉ"
        print(f"{status} - {test_name}")
        if result:
            passed += 1
    
    print(f"\nRésultat: {passed}/{total} tests réussis")
    
    if passed == total:
        print("\n🎉 Installation réussie! Le système est prêt à l'emploi.")
        print("\nPour lancer l'application:")
        print("  python run_app.py")
        print("\nPour exécuter la démonstration:")
        print("  python examples/demo_complete.py")
    else:
        print(f"\n⚠️  {total - passed} test(s) ont échoué. Vérifiez l'installation.")
        print("\nSolutions possibles:")
        print("  1. Réinstaller les dépendances: pip install -r requirements.txt")
        print("  2. Vérifier la version de Python: python --version")
        print("  3. Consulter le guide d'installation: INSTALLATION.md")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
