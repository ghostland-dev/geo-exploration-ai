"""
Modélisateur 3D du sous-sol pour l'exploration géologique
Reconstruction 3D prédictive intégrant données diverses
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional, Union, Any
import logging
from scipy.interpolate import griddata, RBFInterpolator
from scipy.spatial import cKDTree
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel, Matern
import pyvista as pv
import vtk
from vtk.util import numpy_support
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import plotly.graph_objects as go
from plotly.subplots import make_subplots

logger = logging.getLogger(__name__)

class SubsurfaceModeler:
    """
    Modélisateur 3D du sous-sol pour l'exploration géologique et minière
    """
    
    def __init__(self, grid_resolution: Tuple[int, int, int] = (100, 100, 50)):
        """
        Initialise le modélisateur 3D
        
        Args:
            grid_resolution: Résolution de la grille 3D (x, y, z)
        """
        self.grid_resolution = grid_resolution
        self.grid_coords = None
        self.model_3d = None
        self.uncertainty_model = None
        self.geological_units = {}
        self.property_models = {}
        
    def create_3d_grid(self, bounds: Tuple[float, float, float, float, float, float]) -> np.ndarray:
        """
        Crée une grille 3D régulière
        
        Args:
            bounds: Limites de la grille (x_min, x_max, y_min, y_max, z_min, z_max)
            
        Returns:
            Coordonnées de la grille 3D
        """
        x_min, x_max, y_min, y_max, z_min, z_max = bounds
        
        x = np.linspace(x_min, x_max, self.grid_resolution[0])
        y = np.linspace(y_min, y_max, self.grid_resolution[1])
        z = np.linspace(z_min, z_max, self.grid_resolution[2])
        
        X, Y, Z = np.meshgrid(x, y, z, indexing='ij')
        self.grid_coords = np.stack([X.flatten(), Y.flatten(), Z.flatten()], axis=1)
        
        logger.info(f"Grille 3D créée: {self.grid_coords.shape[0]} points")
        return self.grid_coords
    
    def interpolate_seismic_data(self, seismic_data: np.ndarray, 
                               seismic_coords: np.ndarray) -> np.ndarray:
        """
        Interpole les données sismiques sur la grille 3D
        
        Args:
            seismic_data: Données sismiques (n_samples, n_traces, n_samples_time)
            seismic_coords: Coordonnées des traces sismiques (n_traces, 3)
            
        Returns:
            Données sismiques interpolées sur la grille 3D
        """
        if self.grid_coords is None:
            raise ValueError("Grille 3D non créée. Appelez create_3d_grid() d'abord.")
        
        # Redimensionner les données sismiques
        n_samples, n_traces, n_time = seismic_data.shape
        
        # Créer les coordonnées 3D pour chaque échantillon sismique
        seismic_3d_coords = []
        seismic_3d_values = []
        
        for i in range(n_traces):
            trace_coords = seismic_coords[i]  # [x, y, z_surface]
            for j in range(n_time):
                # Calculer la profondeur pour chaque échantillon temporel
                depth = trace_coords[2] + j * 0.004 * 2000  # Vitesse sismique approximative
                coord_3d = [trace_coords[0], trace_coords[1], depth]
                seismic_3d_coords.append(coord_3d)
                seismic_3d_values.append(seismic_data[:, i, j])
        
        seismic_3d_coords = np.array(seismic_3d_coords)
        seismic_3d_values = np.array(seismic_3d_values)
        
        # Interpolation sur la grille 3D
        interpolated_data = np.zeros((self.grid_coords.shape[0], n_samples))
        
        for i in range(n_samples):
            values = seismic_3d_values[:, i]
            interpolated_values = griddata(
                seismic_3d_coords, values, self.grid_coords,
                method='linear', fill_value=0.0
            )
            interpolated_data[:, i] = interpolated_values
        
        return interpolated_data
    
    def interpolate_geophysical_data(self, geophysical_data: Dict[str, np.ndarray],
                                   geophysical_coords: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Interpole les données géophysiques sur la grille 3D
        
        Args:
            geophysical_data: Données géophysiques par type
            geophysical_coords: Coordonnées des mesures géophysiques
            
        Returns:
            Données géophysiques interpolées sur la grille 3D
        """
        if self.grid_coords is None:
            raise ValueError("Grille 3D non créée. Appelez create_3d_grid() d'abord.")
        
        interpolated_data = {}
        
        for data_type, data_values in geophysical_data.items():
            if data_values.ndim == 2:  # Données 2D (surface)
                # Étendre verticalement avec décroissance
                interpolated_values = self._extend_2d_to_3d(
                    data_values, geophysical_coords, data_type
                )
            else:  # Données 3D existantes
                interpolated_values = griddata(
                    geophysical_coords, data_values.flatten(),
                    self.grid_coords, method='linear', fill_value=0.0
                )
            
            interpolated_data[data_type] = interpolated_values
        
        return interpolated_data
    
    def _extend_2d_to_3d(self, data_2d: np.ndarray, coords_2d: np.ndarray,
                        data_type: str) -> np.ndarray:
        """
        Étend les données 2D vers 3D avec décroissance verticale
        
        Args:
            data_2d: Données 2D
            coords_2d: Coordonnées 2D
            data_type: Type de données géophysiques
            
        Returns:
            Données 3D étendues
        """
        # Interpolation sur la surface
        surface_values = griddata(
            coords_2d, data_2d.flatten(),
            self.grid_coords[:, :2], method='linear', fill_value=0.0
        )
        
        # Décroissance verticale selon le type de données
        if data_type in ['magnetic', 'gravity']:
            # Décroissance en 1/r^2 pour les champs potentiels
            z_surface = np.mean(coords_2d[:, 2]) if coords_2d.shape[1] > 2 else 0
            z_diff = self.grid_coords[:, 2] - z_surface
            decay_factor = 1.0 / (1.0 + (z_diff / 1000.0) ** 2)  # 1km de profondeur caractéristique
        else:
            # Décroissance exponentielle pour les autres données
            z_surface = np.mean(coords_2d[:, 2]) if coords_2d.shape[1] > 2 else 0
            z_diff = self.grid_coords[:, 2] - z_surface
            decay_factor = np.exp(-z_diff / 500.0)  # 500m de profondeur caractéristique
        
        return surface_values * decay_factor
    
    def create_geological_model(self, seismic_data: np.ndarray,
                              geophysical_data: Dict[str, np.ndarray],
                              geological_constraints: Dict[str, Any] = None) -> Dict[str, np.ndarray]:
        """
        Crée un modèle géologique 3D intégré
        
        Args:
            seismic_data: Données sismiques interpolées
            geophysical_data: Données géophysiques interpolées
            geological_constraints: Contraintes géologiques
            
        Returns:
            Modèle géologique 3D
        """
        model_3d = {}
        
        # Classification des unités géologiques basée sur les données sismiques
        seismic_attributes = self._compute_seismic_attributes_3d(seismic_data)
        geological_units = self._classify_geological_units(seismic_attributes)
        model_3d['geological_units'] = geological_units
        
        # Modélisation des propriétés physiques
        physical_properties = self._model_physical_properties(
            seismic_data, geophysical_data, geological_units
        )
        model_3d['physical_properties'] = physical_properties
        
        # Modélisation de la porosité et perméabilité
        reservoir_properties = self._model_reservoir_properties(
            geological_units, physical_properties
        )
        model_3d['reservoir_properties'] = reservoir_properties
        
        # Modélisation des failles et fractures
        structural_features = self._model_structural_features(
            seismic_attributes, geological_units
        )
        model_3d['structural_features'] = structural_features
        
        self.model_3d = model_3d
        return model_3d
    
    def _compute_seismic_attributes_3d(self, seismic_data: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Calcule les attributs sismiques 3D
        
        Args:
            seismic_data: Données sismiques interpolées
            
        Returns:
            Attributs sismiques 3D
        """
        attributes = {}
        
        # Amplitude RMS
        attributes['rms_amplitude'] = np.sqrt(np.mean(seismic_data**2, axis=1))
        
        # Variance
        attributes['variance'] = np.var(seismic_data, axis=1)
        
        # Gradient
        attributes['gradient'] = np.sqrt(np.sum(np.gradient(seismic_data, axis=1)**2, axis=1))
        
        # Cohérence (approximation)
        attributes['coherence'] = 1.0 / (1.0 + attributes['variance'])
        
        return attributes
    
    def _classify_geological_units(self, seismic_attributes: Dict[str, np.ndarray]) -> np.ndarray:
        """
        Classifie les unités géologiques basée sur les attributs sismiques
        
        Args:
            seismic_attributes: Attributs sismiques 3D
            
        Returns:
            Classification des unités géologiques
        """
        # Règles de classification basées sur les attributs
        units = np.zeros(self.grid_coords.shape[0], dtype=int)
        
        # Unités basées sur l'amplitude RMS
        rms = seismic_attributes['rms_amplitude']
        rms_thresholds = np.percentile(rms, [25, 50, 75])
        
        units[rms < rms_thresholds[0]] = 1  # Sédiments fins
        units[(rms >= rms_thresholds[0]) & (rms < rms_thresholds[1])] = 2  # Sédiments moyens
        units[(rms >= rms_thresholds[1]) & (rms < rms_thresholds[2])] = 3  # Sédiments grossiers
        units[rms >= rms_thresholds[2]] = 4  # Roches consolidées
        
        # Ajustements basés sur la cohérence
        coherence = seismic_attributes['coherence']
        low_coherence = coherence < np.percentile(coherence, 20)
        units[low_coherence] = 5  # Zones de failles/fractures
        
        return units
    
    def _model_physical_properties(self, seismic_data: np.ndarray,
                                 geophysical_data: Dict[str, np.ndarray],
                                 geological_units: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Modélise les propriétés physiques du sous-sol
        
        Args:
            seismic_data: Données sismiques
            geophysical_data: Données géophysiques
            geological_units: Unités géologiques
            
        Returns:
            Propriétés physiques modélisées
        """
        properties = {}
        
        # Vitesse sismique (P-wave)
        vp = self._estimate_velocity(seismic_data, geological_units)
        properties['vp'] = vp
        
        # Densité (basée sur la gravité)
        if 'gravity' in geophysical_data:
            density = self._estimate_density(geophysical_data['gravity'], geological_units)
            properties['density'] = density
        else:
            # Densité par défaut basée sur les unités géologiques
            density_map = {1: 2.0, 2: 2.2, 3: 2.4, 4: 2.6, 5: 2.3}
            density = np.array([density_map.get(unit, 2.5) for unit in geological_units])
            properties['density'] = density
        
        # Susceptibilité magnétique
        if 'magnetic' in geophysical_data:
            susceptibility = self._estimate_susceptibility(geophysical_data['magnetic'], geological_units)
            properties['susceptibility'] = susceptibility
        else:
            susceptibility_map = {1: 0.001, 2: 0.01, 3: 0.1, 4: 0.05, 5: 0.2}
            susceptibility = np.array([susceptibility_map.get(unit, 0.05) for unit in geological_units])
            properties['susceptibility'] = susceptibility
        
        # Résistivité électrique
        if 'em' in geophysical_data:
            resistivity = geophysical_data['em']
            properties['resistivity'] = resistivity
        else:
            resistivity_map = {1: 10, 2: 50, 3: 100, 4: 1000, 5: 5}
            resistivity = np.array([resistivity_map.get(unit, 100) for unit in geological_units])
            properties['resistivity'] = resistivity
        
        return properties
    
    def _estimate_velocity(self, seismic_data: np.ndarray, geological_units: np.ndarray) -> np.ndarray:
        """
        Estime la vitesse sismique P-wave
        
        Args:
            seismic_data: Données sismiques
            geological_units: Unités géologiques
            
        Returns:
            Vitesses sismiques estimées
        """
        # Vitesses de base par unité géologique (m/s)
        velocity_map = {1: 2000, 2: 2500, 3: 3000, 4: 4000, 5: 3500}
        base_velocity = np.array([velocity_map.get(unit, 3000) for unit in geological_units])
        
        # Ajustement basé sur l'amplitude sismique
        amplitude_factor = np.sqrt(np.mean(seismic_data**2, axis=1))
        amplitude_factor = (amplitude_factor - np.min(amplitude_factor)) / (np.max(amplitude_factor) - np.min(amplitude_factor))
        
        # Variation de ±20% basée sur l'amplitude
        velocity_variation = 1.0 + 0.4 * (amplitude_factor - 0.5)
        
        return base_velocity * velocity_variation
    
    def _estimate_density(self, gravity_data: np.ndarray, geological_units: np.ndarray) -> np.ndarray:
        """
        Estime la densité basée sur les données gravimétriques
        
        Args:
            gravity_data: Données gravimétriques
            geological_units: Unités géologiques
            
        Returns:
            Densités estimées
        """
        # Densité de base par unité géologique (g/cm³)
        density_map = {1: 2.0, 2: 2.2, 3: 2.4, 4: 2.6, 5: 2.3}
        base_density = np.array([density_map.get(unit, 2.5) for unit in geological_units])
        
        # Ajustement basé sur l'anomalie gravimétrique
        gravity_factor = (gravity_data - np.mean(gravity_data)) / np.std(gravity_data)
        density_variation = 1.0 + 0.1 * gravity_factor
        
        return base_density * density_variation
    
    def _estimate_susceptibility(self, magnetic_data: np.ndarray, geological_units: np.ndarray) -> np.ndarray:
        """
        Estime la susceptibilité magnétique
        
        Args:
            magnetic_data: Données magnétiques
            geological_units: Unités géologiques
            
        Returns:
            Susceptibilités magnétiques estimées
        """
        # Susceptibilité de base par unité géologique (SI)
        susceptibility_map = {1: 0.001, 2: 0.01, 3: 0.1, 4: 0.05, 5: 0.2}
        base_susceptibility = np.array([susceptibility_map.get(unit, 0.05) for unit in geological_units])
        
        # Ajustement basé sur l'anomalie magnétique
        magnetic_factor = (magnetic_data - np.mean(magnetic_data)) / np.std(magnetic_data)
        susceptibility_variation = 1.0 + 0.5 * magnetic_factor
        
        return base_susceptibility * susceptibility_variation
    
    def _model_reservoir_properties(self, geological_units: np.ndarray,
                                  physical_properties: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
        """
        Modélise les propriétés de réservoir
        
        Args:
            geological_units: Unités géologiques
            physical_properties: Propriétés physiques
            
        Returns:
            Propriétés de réservoir
        """
        properties = {}
        
        # Porosité (basée sur la vitesse sismique)
        vp = physical_properties['vp']
        # Relation empirique de Wyllie
        porosity = 0.5 * (1.0 - 2000.0 / vp)
        porosity = np.clip(porosity, 0.0, 0.4)  # Limiter entre 0 et 40%
        properties['porosity'] = porosity
        
        # Perméabilité (relation empirique avec la porosité)
        permeability = 0.01 * (porosity ** 3) * 1000  # mD
        properties['permeability'] = permeability
        
        # Saturation en eau (basée sur la résistivité)
        resistivity = physical_properties['resistivity']
        # Loi d'Archie simplifiée
        water_saturation = np.sqrt(1.0 / resistivity) * 0.5
        water_saturation = np.clip(water_saturation, 0.0, 1.0)
        properties['water_saturation'] = water_saturation
        
        return properties
    
    def _model_structural_features(self, seismic_attributes: Dict[str, np.ndarray],
                                 geological_units: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Modélise les caractéristiques structurales (failles, fractures)
        
        Args:
            seismic_attributes: Attributs sismiques
            geological_units: Unités géologiques
            
        Returns:
            Caractéristiques structurales
        """
        features = {}
        
        # Probabilité de faille (basée sur la cohérence)
        coherence = seismic_attributes['coherence']
        fault_probability = 1.0 - coherence
        features['fault_probability'] = fault_probability
        
        # Orientation des failles (approximation basée sur le gradient)
        gradient = seismic_attributes['gradient']
        fault_orientation = np.arctan2(gradient, np.ones_like(gradient)) * 180 / np.pi
        features['fault_orientation'] = fault_orientation
        
        # Densité de fractures (basée sur la variance)
        variance = seismic_attributes['variance']
        fracture_density = variance / np.max(variance)
        features['fracture_density'] = fracture_density
        
        return features
    
    def predict_mineral_potential(self, model_3d: Dict[str, np.ndarray],
                                mineral_indicators: Dict[str, Any] = None) -> Dict[str, np.ndarray]:
        """
        Prédit le potentiel minéral basé sur le modèle 3D
        
        Args:
            model_3d: Modèle géologique 3D
            mineral_indicators: Indicateurs minéraux spécifiques
            
        Returns:
            Prédictions de potentiel minéral
        """
        predictions = {}
        
        # Potentiel pétrolier
        reservoir_props = model_3d['reservoir_properties']
        porosity = reservoir_props['porosity']
        permeability = reservoir_props['permeability']
        water_saturation = reservoir_props['water_saturation']
        
        # Score de potentiel pétrolier
        oil_potential = porosity * permeability * (1.0 - water_saturation)
        predictions['oil_potential'] = oil_potential
        
        # Potentiel minéral métallique
        physical_props = model_3d['physical_properties']
        resistivity = physical_props['resistivity']
        susceptibility = physical_props['susceptibility']
        
        # Score de potentiel minéral (zones de faible résistivité et forte susceptibilité)
        mineral_potential = (1.0 / resistivity) * susceptibility
        predictions['mineral_potential'] = mineral_potential
        
        # Potentiel géothermique
        structural_features = model_3d['structural_features']
        fault_probability = structural_features['fault_probability']
        fracture_density = structural_features['fracture_density']
        
        # Score de potentiel géothermique (zones de failles et fractures)
        geothermal_potential = fault_probability * fracture_density
        predictions['geothermal_potential'] = geothermal_potential
        
        return predictions
    
    def visualize_3d_model(self, model_3d: Dict[str, np.ndarray],
                          property_name: str = 'geological_units',
                          slice_axis: str = 'z',
                          slice_index: int = None) -> plt.Figure:
        """
        Visualise le modèle 3D
        
        Args:
            model_3d: Modèle géologique 3D
            property_name: Propriété à visualiser
            slice_axis: Axe de coupe ('x', 'y', 'z')
            slice_index: Index de la coupe
            
        Returns:
            Figure matplotlib
        """
        if property_name not in model_3d:
            raise ValueError(f"Propriété '{property_name}' non trouvée dans le modèle")
        
        data = model_3d[property_name]
        
        # Redimensionner les données selon la grille
        grid_shape = self.grid_resolution
        data_3d = data.reshape(grid_shape)
        
        if slice_index is None:
            slice_index = grid_shape[2] // 2  # Coupe centrale par défaut
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # Coupe selon l'axe Z
        if slice_axis == 'z':
            slice_data = data_3d[:, :, slice_index]
            axes[0, 0].imshow(slice_data.T, aspect='auto', origin='lower')
            axes[0, 0].set_title(f'Coupe Z à l\'index {slice_index}')
            axes[0, 0].set_xlabel('X')
            axes[0, 0].set_ylabel('Y')
        
        # Coupe selon l'axe X
        slice_data_x = data_3d[slice_index, :, :]
        axes[0, 1].imshow(slice_data_x.T, aspect='auto', origin='lower')
        axes[0, 1].set_title(f'Coupe X à l\'index {slice_index}')
        axes[0, 1].set_xlabel('Y')
        axes[0, 1].set_ylabel('Z')
        
        # Coupe selon l'axe Y
        slice_data_y = data_3d[:, slice_index, :]
        axes[1, 0].imshow(slice_data_y.T, aspect='auto', origin='lower')
        axes[1, 0].set_title(f'Coupe Y à l\'index {slice_index}')
        axes[1, 0].set_xlabel('X')
        axes[1, 0].set_ylabel('Z')
        
        # Histogramme de la propriété
        axes[1, 1].hist(data, bins=50, alpha=0.7, edgecolor='black')
        axes[1, 1].set_title(f'Distribution de {property_name}')
        axes[1, 1].set_xlabel('Valeur')
        axes[1, 1].set_ylabel('Fréquence')
        
        plt.tight_layout()
        return fig
    
    def create_pyvista_visualization(self, model_3d: Dict[str, np.ndarray],
                                   property_name: str = 'geological_units') -> pv.Plotter:
        """
        Crée une visualisation 3D interactive avec PyVista
        
        Args:
            model_3d: Modèle géologique 3D
            property_name: Propriété à visualiser
            
        Returns:
            Plotter PyVista
        """
        if property_name not in model_3d:
            raise ValueError(f"Propriété '{property_name}' non trouvée dans le modèle")
        
        data = model_3d[property_name]
        
        # Créer la grille 3D
        grid = pv.StructuredGrid()
        grid.dimensions = self.grid_resolution
        
        # Définir les coordonnées
        x = np.linspace(0, 1000, self.grid_resolution[0])  # 1km en X
        y = np.linspace(0, 1000, self.grid_resolution[1])  # 1km en Y
        z = np.linspace(0, -500, self.grid_resolution[2])  # 500m de profondeur
        
        xx, yy, zz = np.meshgrid(x, y, z, indexing='ij')
        grid.points = np.column_stack([xx.ravel(), yy.ravel(), zz.ravel()])
        
        # Ajouter les données
        grid[property_name] = data
        
        # Créer le plotter
        plotter = pv.Plotter()
        
        # Visualisation par volume
        plotter.add_volume(grid, scalars=property_name, opacity='linear')
        
        # Ajouter des coupes
        plotter.add_mesh_slice(grid, scalars=property_name, normal=[0, 0, 1])
        plotter.add_mesh_slice(grid, scalars=property_name, normal=[1, 0, 0])
        plotter.add_mesh_slice(grid, scalars=property_name, normal=[0, 1, 0])
        
        plotter.add_axes()
        plotter.add_title(f'Modèle 3D - {property_name}')
        
        return plotter
    
    def export_model(self, model_3d: Dict[str, np.ndarray], 
                    file_path: str, format: str = 'vtk') -> None:
        """
        Exporte le modèle 3D vers un fichier
        
        Args:
            model_3d: Modèle géologique 3D
            file_path: Chemin du fichier d'export
            format: Format d'export ('vtk', 'ply', 'obj')
        """
        # Créer la grille PyVista
        grid = pv.StructuredGrid()
        grid.dimensions = self.grid_resolution
        
        # Coordonnées
        x = np.linspace(0, 1000, self.grid_resolution[0])
        y = np.linspace(0, 1000, self.grid_resolution[1])
        z = np.linspace(0, -500, self.grid_resolution[2])
        
        xx, yy, zz = np.meshgrid(x, y, z, indexing='ij')
        grid.points = np.column_stack([xx.ravel(), yy.ravel(), zz.ravel()])
        
        # Ajouter toutes les propriétés
        for prop_name, prop_data in model_3d.items():
            if isinstance(prop_data, np.ndarray) and prop_data.size == grid.n_points:
                grid[prop_name] = prop_data
        
        # Export
        if format.lower() == 'vtk':
            grid.save(file_path)
        elif format.lower() == 'ply':
            grid.save(file_path)
        elif format.lower() == 'obj':
            grid.save(file_path)
        else:
            raise ValueError(f"Format d'export non supporté: {format}")
        
        logger.info(f"Modèle 3D exporté vers {file_path}")
    
    def generate_model_report(self, model_3d: Dict[str, np.ndarray]) -> Dict[str, Any]:
        """
        Génère un rapport du modèle 3D
        
        Args:
            model_3d: Modèle géologique 3D
            
        Returns:
            Rapport du modèle
        """
        report = {
            'summary': {
                'grid_resolution': self.grid_resolution,
                'total_cells': np.prod(self.grid_resolution),
                'properties_modeled': list(model_3d.keys())
            },
            'geological_units': {},
            'reservoir_analysis': {},
            'structural_analysis': {},
            'recommendations': []
        }
        
        # Analyse des unités géologiques
        if 'geological_units' in model_3d:
            units = model_3d['geological_units']
            unique_units, counts = np.unique(units, return_counts=True)
            unit_percentages = counts / len(units) * 100
            
            for unit, count, percentage in zip(unique_units, counts, unit_percentages):
                report['geological_units'][f'unit_{unit}'] = {
                    'count': int(count),
                    'percentage': float(percentage)
                }
        
        # Analyse des propriétés de réservoir
        if 'reservoir_properties' in model_3d:
            reservoir_props = model_3d['reservoir_properties']
            
            for prop_name, prop_data in reservoir_props.items():
                report['reservoir_analysis'][prop_name] = {
                    'mean': float(np.mean(prop_data)),
                    'std': float(np.std(prop_data)),
                    'min': float(np.min(prop_data)),
                    'max': float(np.max(prop_data))
                }
        
        # Analyse structurale
        if 'structural_features' in model_3d:
            structural_features = model_3d['structural_features']
            
            for feature_name, feature_data in structural_features.items():
                report['structural_analysis'][feature_name] = {
                    'mean': float(np.mean(feature_data)),
                    'std': float(np.std(feature_data)),
                    'high_risk_zones': int(np.sum(feature_data > np.percentile(feature_data, 90)))
                }
        
        # Recommandations
        if 'reservoir_properties' in model_3d:
            porosity = model_3d['reservoir_properties']['porosity']
            high_porosity_zones = np.sum(porosity > 0.15)
            if high_porosity_zones > 0:
                report['recommendations'].append(f"{high_porosity_zones} zones de haute porosité identifiées")
        
        if 'structural_features' in model_3d:
            fault_prob = model_3d['structural_features']['fault_probability']
            high_fault_zones = np.sum(fault_prob > 0.7)
            if high_fault_zones > 0:
                report['recommendations'].append(f"{high_fault_zones} zones de forte probabilité de failles")
        
        return report
