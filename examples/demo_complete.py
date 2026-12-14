#!/usr/bin/env python3
"""
Démonstration complète du système d'exploration géologique et minière
Exemple d'utilisation de tous les modules principaux
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Ajouter le chemin du projet
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from src.multimodal_analysis import (
    SeismicAnalyzer, GeophysicalAnalyzer, SatelliteAnalyzer,
    TextAnalyzer, MultimodalFusion
)
from src.modeling_3d import SubsurfaceModeler, DrillingOptimizer

def create_demo_data():
    """Crée des données de démonstration"""
    print("🔧 Création des données de démonstration...")
    
    # Données sismiques simulées
    n_traces = 20
    n_samples = 50
    n_time = 100
    seismic_data = np.random.randn(n_samples, n_traces, n_time)
    
    # Ajouter des événements sismiques
    for i in range(n_traces):
        reflection_time = 30 + i * 2
        if reflection_time < n_time:
            seismic_data[:, i, reflection_time] += 2.0
    
    # Données géophysiques simulées
    x = np.linspace(0, 1000, 25)
    y = np.linspace(0, 1000, 25)
    X, Y = np.meshgrid(x, y)
    
    magnetic_data = 100 * np.exp(-((X-500)**2 + (Y-500)**2) / 100000) + 10*np.random.randn(25, 25)
    gravity_data = 50 * np.exp(-((X-300)**2 + (Y-700)**2) / 80000) + 5*np.random.randn(25, 25)
    
    # Données satellitaires simulées
    satellite_data = np.random.rand(6, 50, 50)  # 6 bandes spectrales
    
    # Texte géologique simulé
    geological_text = """
    Rapport d'exploration géologique - Zone de démonstration
    
    L'étude géologique révèle la présence de formations sédimentaires d'âge crétacé.
    Des failles normales orientées N-S ont été identifiées à une profondeur de 200 mètres.
    L'analyse des échantillons révèle une teneur en cuivre de 2.5% et en or de 0.8 g/t.
    La porosité moyenne des réservoirs est de 18% avec une perméabilité de 50 mD.
    """
    
    return {
        'seismic': seismic_data,
        'magnetic': magnetic_data,
        'gravity': gravity_data,
        'satellite': satellite_data,
        'text': geological_text
    }

def demo_seismic_analysis(seismic_data):
    """Démonstration de l'analyse sismique"""
    print("\n📊 Analyse des données sismiques...")
    
    analyzer = SeismicAnalyzer(sample_rate=0.004)
    
    # Prétraitement
    processed_data = analyzer.preprocess_seismic(seismic_data)
    
    # Extraction des attributs
    attributes = analyzer.extract_seismic_attributes(processed_data)
    
    # Détection des caractéristiques
    features = analyzer.detect_geological_features(attributes)
    
    # Rapport
    report = analyzer.generate_seismic_report(features)
    
    print(f"  ✅ Attributs extraits: {len(attributes)}")
    print(f"  ✅ Caractéristiques détectées: {sum(len(coords) for coords in features.values())}")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return attributes, features

def demo_geophysical_analysis(magnetic_data, gravity_data):
    """Démonstration de l'analyse géophysique"""
    print("\n🧲 Analyse des données géophysiques...")
    
    analyzer = GeophysicalAnalyzer()
    
    # Traitement des données magnétiques
    magnetic_processed = analyzer.process_magnetic_data(magnetic_data)
    
    # Traitement des données gravimétriques
    gravity_processed = analyzer.process_gravity_data(gravity_data)
    
    # Détection des structures
    structures = analyzer.detect_geological_structures({
        'magnetic': magnetic_processed,
        'gravity': gravity_processed
    })
    
    # Rapport
    report = analyzer.generate_geophysical_report(structures)
    
    print(f"  ✅ Données magnétiques traitées: {len(magnetic_processed)} attributs")
    print(f"  ✅ Données gravimétriques traitées: {len(gravity_processed)} attributs")
    print(f"  ✅ Structures détectées: {sum(len(coords) for coords in structures.values())}")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return magnetic_processed, gravity_processed, structures

def demo_satellite_analysis(satellite_data):
    """Démonstration de l'analyse satellitaire"""
    print("\n🛰️ Analyse des images satellites...")
    
    analyzer = SatelliteAnalyzer()
    
    # Prétraitement
    processed_data = analyzer.preprocess_satellite_data(satellite_data)
    
    # Calcul des indices spectraux
    indices = analyzer.compute_spectral_indices(processed_data)
    
    # Détection des caractéristiques
    features = analyzer.detect_geological_features(indices)
    
    # Rapport
    report = analyzer.generate_satellite_report(features, indices)
    
    print(f"  ✅ Indices spectraux calculés: {len(indices)}")
    print(f"  ✅ Caractéristiques détectées: {sum(len(coords) for coords in features.values())}")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return indices, features

def demo_text_analysis(text):
    """Démonstration de l'analyse textuelle"""
    print("\n📝 Analyse textuelle...")
    
    analyzer = TextAnalyzer()
    
    # Prétraitement
    processed_text = analyzer.preprocess_text(text)
    
    # Extraction des entités
    entities = analyzer.extract_geological_entities(text)
    
    # Extraction des concepts
    concepts = analyzer.extract_geological_concepts(text)
    
    # Extraction des mesures
    measurements = analyzer.extract_measurements(text)
    
    # Rapport
    report = analyzer.generate_text_report(text)
    
    print(f"  ✅ Entités extraites: {sum(len(ents) for ents in entities.values())}")
    print(f"  ✅ Concepts détectés: {len(concepts)}")
    print(f"  ✅ Mesures extraites: {sum(len(meas) for meas in measurements.values())}")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return entities, concepts, measurements

def demo_multimodal_fusion(seismic_attrs, geophysical_data, satellite_indices, text_concepts):
    """Démonstration de la fusion multimodale"""
    print("\n🔄 Fusion multimodale...")
    
    fusion_system = MultimodalFusion(fusion_method="ensemble")
    
    # Préparer les données
    seismic_features = {k: v for k, v in seismic_attrs.items() if isinstance(v, np.ndarray)}
    geophysical_features = {f'magnetic_{k}': v.flatten() for k, v in geophysical_data[0].items()}
    geophysical_features.update({f'gravity_{k}': v.flatten() for k, v in geophysical_data[1].items()})
    satellite_features = {k: v.flatten() for k, v in satellite_indices.items()}
    text_features = {'concepts': text_concepts}
    
    # Créer les caractéristiques multimodales
    multimodal_features = fusion_system.create_multimodal_features(
        seismic_features, geophysical_features, satellite_features, text_features
    )
    
    # Détection d'anomalies
    anomalies = fusion_system.detect_anomalies(multimodal_features)
    
    # Entraînement simulé
    n_samples = multimodal_features.shape[0]
    labels = np.random.randint(0, 3, n_samples)
    fusion_system.train_fusion_model(multimodal_features, labels, task_type="classification")
    
    # Prédictions
    predictions = fusion_system.predict_geological_potential(multimodal_features)
    
    # Rapport
    report = fusion_system.generate_fusion_report(multimodal_features, predictions, anomalies)
    
    print(f"  ✅ Caractéristiques multimodales: {multimodal_features.shape}")
    print(f"  ✅ Anomalies détectées: {np.sum(anomalies)}")
    print(f"  ✅ Prédictions générées: {len(predictions)}")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return multimodal_features, predictions, anomalies

def demo_3d_modeling(seismic_data, geophysical_data):
    """Démonstration de la modélisation 3D"""
    print("\n🏗️ Modélisation 3D du sous-sol...")
    
    modeler = SubsurfaceModeler(grid_resolution=(30, 30, 15))
    
    # Créer la grille 3D
    bounds = (0, 1000, 0, 1000, -500, 0)
    grid_coords = modeler.create_3d_grid(bounds)
    
    # Données sismiques
    seismic_coords = np.column_stack([
        np.linspace(0, 1000, seismic_data.shape[1]),
        np.linspace(0, 1000, seismic_data.shape[1]),
        np.zeros(seismic_data.shape[1])
    ])
    seismic_interpolated = modeler.interpolate_seismic_data(seismic_data, seismic_coords)
    
    # Données géophysiques
    x = np.linspace(0, 1000, 25)
    y = np.linspace(0, 1000, 25)
    X, Y = np.meshgrid(x, y)
    geophysical_coords = np.column_stack([X.flatten(), Y.flatten(), np.zeros(625)])
    
    geophysical_data_dict = {
        'magnetic': geophysical_data[0]['horizontal_gradient'],
        'gravity': geophysical_data[1]['horizontal_gradient']
    }
    geophysical_interpolated = modeler.interpolate_geophysical_data(
        geophysical_data_dict, geophysical_coords
    )
    
    # Créer le modèle 3D
    model_3d = modeler.create_geological_model(
        seismic_interpolated, geophysical_interpolated
    )
    
    # Prédire le potentiel minéral
    mineral_potential = modeler.predict_mineral_potential(model_3d)
    
    # Rapport
    report = modeler.generate_model_report(model_3d)
    
    print(f"  ✅ Grille 3D créée: {grid_coords.shape[0]} points")
    print(f"  ✅ Modèle 3D créé: {len(model_3d)} propriétés")
    print(f"  ✅ Potentiel minéral prédit: {len(mineral_potential)} types")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return model_3d, mineral_potential, grid_coords

def demo_drilling_optimization(model_3d, grid_coords):
    """Démonstration de l'optimisation des forages"""
    print("\n⛏️ Optimisation des zones de forage...")
    
    optimizer = DrillingOptimizer()
    optimizer.set_drilling_costs(base_cost=100000.0, depth_factor=100.0)
    
    # Optimiser les localisations
    results = optimizer.optimize_drilling_locations(
        model_3d=model_3d,
        grid_coords=grid_coords,
        n_wells=3,
        budget=500000.0,
        method="genetic"
    )
    
    # Analyser les risques
    risk_analysis = optimizer.analyze_drilling_risk(
        results['optimal_locations'], model_3d, grid_coords
    )
    
    # Rapport
    report = optimizer.generate_optimization_report(results)
    
    print(f"  ✅ Puits optimisés: {len(results['optimal_locations'])}")
    print(f"  ✅ Coût total: {results['total_cost']:,.0f} €")
    print(f"  ✅ Score moyen: {results['average_score']:.3f}")
    print(f"  ✅ Efficacité: {results['cost_efficiency']:.6f}")
    print(f"  ✅ Recommandations: {len(report['recommendations'])}")
    
    return results, risk_analysis

def main():
    """Fonction principale de démonstration"""
    print("🚀 Démonstration du Système d'Exploration Géologique et Minière IA")
    print("=" * 70)
    
    # Créer les données de démonstration
    data = create_demo_data()
    
    # Analyse multimodale
    seismic_attrs, seismic_features = demo_seismic_analysis(data['seismic'])
    geophysical_data = demo_geophysical_analysis(data['magnetic'], data['gravity'])
    satellite_indices, satellite_features = demo_satellite_analysis(data['satellite'])
    text_entities, text_concepts, text_measurements = demo_text_analysis(data['text'])
    
    # Fusion multimodale
    multimodal_features, predictions, anomalies = demo_multimodal_fusion(
        seismic_attrs, geophysical_data, satellite_indices, text_concepts
    )
    
    # Modélisation 3D
    model_3d, mineral_potential, grid_coords = demo_3d_modeling(
        data['seismic'], geophysical_data
    )
    
    # Optimisation des forages
    drilling_results, risk_analysis = demo_drilling_optimization(model_3d, grid_coords)
    
    # Résumé final
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DE LA DÉMONSTRATION")
    print("=" * 70)
    
    print(f"✅ Analyse sismique: {len(seismic_attrs)} attributs extraits")
    print(f"✅ Analyse géophysique: {len(geophysical_data[0]) + len(geophysical_data[1])} attributs traités")
    print(f"✅ Analyse satellitaire: {len(satellite_indices)} indices calculés")
    print(f"✅ Analyse textuelle: {sum(len(ents) for ents in text_entities.values())} entités extraites")
    print(f"✅ Fusion multimodale: {multimodal_features.shape[1]} caractéristiques fusionnées")
    print(f"✅ Modélisation 3D: {len(model_3d)} propriétés modélisées")
    print(f"✅ Optimisation forage: {len(drilling_results['optimal_locations'])} puits optimisés")
    
    print(f"\n💰 Économies estimées: {500000 - drilling_results['total_cost']:,.0f} €")
    print(f"🎯 Score de confiance moyen: {drilling_results['average_score']:.1%}")
    print(f"⚠️ Anomalies détectées: {np.sum(anomalies)}")
    
    print("\n🎉 Démonstration terminée avec succès!")
    print("Le système d'exploration géologique IA est prêt à l'emploi.")

if __name__ == "__main__":
    main()
