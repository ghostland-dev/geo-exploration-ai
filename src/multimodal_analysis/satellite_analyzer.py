"""
Analyseur d'images satellites pour l'exploration géologique
Traite les images satellitaires pour la cartographie géologique et la détection de minéraux
"""

import numpy as np
import pandas as pd
import rasterio
from rasterio.plot import show
from typing import Dict, List, Tuple, Optional, Union
from pathlib import Path
import matplotlib.pyplot as plt
from skimage import filters, segmentation, measure, feature
from skimage.morphology import disk, opening, closing
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import cv2
import logging

logger = logging.getLogger(__name__)

class SatelliteAnalyzer:
    """
    Analyseur d'images satellites pour l'exploration géologique et minière
    """
    
    def __init__(self):
        """
        Initialise l'analyseur d'images satellites
        """
        self.satellite_data = None
        self.metadata = {}
        self.processed_data = {}
        
    def load_satellite_image(self, file_path: Union[str, Path]) -> np.ndarray:
        """
        Charge une image satellite depuis un fichier GeoTIFF
        
        Args:
            file_path: Chemin vers le fichier GeoTIFF
            
        Returns:
            Array numpy contenant les données satellitaires
        """
        try:
            with rasterio.open(file_path) as src:
                # Lecture des données
                self.satellite_data = src.read()
                
                # Stockage des métadonnées
                self.metadata = {
                    'crs': src.crs,
                    'transform': src.transform,
                    'bounds': src.bounds,
                    'width': src.width,
                    'height': src.height,
                    'count': src.count,
                    'dtype': src.dtypes[0]
                }
                
                logger.info(f"Image satellite chargée: {self.satellite_data.shape}")
                return self.satellite_data
                
        except Exception as e:
            logger.error(f"Erreur lors du chargement de l'image satellite: {e}")
            raise
    
    def preprocess_satellite_data(self, data: np.ndarray) -> np.ndarray:
        """
        Prétraitement des données satellitaires
        
        Args:
            data: Données satellitaires brutes
            
        Returns:
            Données prétraitées
        """
        # Normalisation des bandes
        normalized_data = np.zeros_like(data, dtype=np.float32)
        
        for i in range(data.shape[0]):
            band = data[i].astype(np.float32)
            # Normalisation min-max
            band_min = np.percentile(band, 2)
            band_max = np.percentile(band, 98)
            normalized_band = (band - band_min) / (band_max - band_min)
            normalized_band = np.clip(normalized_band, 0, 1)
            normalized_data[i] = normalized_band
        
        # Correction atmosphérique simple (Dark Object Subtraction)
        corrected_data = self._atmospheric_correction(normalized_data)
        
        return corrected_data
    
    def _atmospheric_correction(self, data: np.ndarray) -> np.ndarray:
        """
        Correction atmosphérique simple
        
        Args:
            data: Données normalisées
            
        Returns:
            Données corrigées
        """
        corrected_data = np.zeros_like(data)
        
        for i in range(data.shape[0]):
            band = data[i]
            # Dark Object Subtraction
            dark_pixel = np.percentile(band, 1)
            corrected_band = band - dark_pixel
            corrected_band = np.clip(corrected_band, 0, 1)
            corrected_data[i] = corrected_band
        
        return corrected_data
    
    def compute_spectral_indices(self, data: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Calcule les indices spectraux pour l'analyse géologique
        
        Args:
            data: Données satellitaires prétraitées (C, H, W)
            
        Returns:
            Dictionnaire des indices spectraux
        """
        indices = {}
        
        # Assumer que les bandes sont dans l'ordre: Blue, Green, Red, NIR, SWIR1, SWIR2
        if data.shape[0] >= 6:
            blue = data[0]
            green = data[1]
            red = data[2]
            nir = data[3]
            swir1 = data[4]
            swir2 = data[5]
            
            # NDVI (Normalized Difference Vegetation Index)
            indices['ndvi'] = self._safe_divide(nir - red, nir + red)
            
            # NDWI (Normalized Difference Water Index)
            indices['ndwi'] = self._safe_divide(green - nir, green + nir)
            
            # Iron Oxide Index
            indices['iron_oxide'] = self._safe_divide(red, blue)
            
            # Clay Minerals Index
            indices['clay_minerals'] = self._safe_divide(swir1, swir2)
            
            # Ferric Iron Index
            indices['ferric_iron'] = self._safe_divide(swir1, red)
            
            # Carbonate Index
            indices['carbonate'] = self._safe_divide(swir1, swir2)
            
            # Altered Minerals Index
            indices['altered_minerals'] = self._safe_divide(swir1, nir)
            
            # Vegetation Index
            indices['vegetation'] = self._safe_divide(nir - red, nir + red)
            
        return indices
    
    def _safe_divide(self, numerator: np.ndarray, denominator: np.ndarray, 
                    default_value: float = 0.0) -> np.ndarray:
        """
        Division sécurisée avec gestion des divisions par zéro
        
        Args:
            numerator: Numérateur
            denominator: Dénominateur
            default_value: Valeur par défaut en cas de division par zéro
            
        Returns:
            Résultat de la division
        """
        with np.errstate(divide='ignore', invalid='ignore'):
            result = np.divide(numerator, denominator)
            result = np.nan_to_num(result, nan=default_value, posinf=default_value, neginf=default_value)
        return result
    
    def detect_geological_features(self, indices: Dict[str, np.ndarray]) -> Dict[str, List[Tuple]]:
        """
        Détecte les caractéristiques géologiques à partir des indices spectraux
        
        Args:
            indices: Dictionnaire des indices spectraux
            
        Returns:
            Dictionnaire des caractéristiques détectées
        """
        features = {
            'iron_oxide_zones': [],
            'clay_mineral_zones': [],
            'carbonate_zones': [],
            'altered_rock_zones': [],
            'vegetation_zones': [],
            'water_bodies': [],
            'exposed_rock': []
        }
        
        # Détection des zones d'oxyde de fer
        if 'iron_oxide' in indices:
            iron_oxide = indices['iron_oxide']
            iron_threshold = np.percentile(iron_oxide, 85)
            features['iron_oxide_zones'] = self._mask_to_coordinates(
                iron_oxide > iron_threshold
            )
        
        # Détection des zones de minéraux argileux
        if 'clay_minerals' in indices:
            clay = indices['clay_minerals']
            clay_threshold = np.percentile(clay, 80)
            features['clay_mineral_zones'] = self._mask_to_coordinates(
                clay > clay_threshold
            )
        
        # Détection des zones de carbonate
        if 'carbonate' in indices:
            carbonate = indices['carbonate']
            carbonate_threshold = np.percentile(carbonate, 85)
            features['carbonate_zones'] = self._mask_to_coordinates(
                carbonate > carbonate_threshold
            )
        
        # Détection des zones de roches altérées
        if 'altered_minerals' in indices:
            altered = indices['altered_minerals']
            altered_threshold = np.percentile(altered, 80)
            features['altered_rock_zones'] = self._mask_to_coordinates(
                altered > altered_threshold
            )
        
        # Détection de la végétation
        if 'vegetation' in indices:
            vegetation = indices['vegetation']
            veg_threshold = np.percentile(vegetation, 70)
            features['vegetation_zones'] = self._mask_to_coordinates(
                vegetation > veg_threshold
            )
        
        # Détection des plans d'eau
        if 'ndwi' in indices:
            ndwi = indices['ndwi']
            water_threshold = np.percentile(ndwi, 90)
            features['water_bodies'] = self._mask_to_coordinates(
                ndwi > water_threshold
            )
        
        # Détection des roches exposées (faible végétation, forte réflectance)
        if 'vegetation' in indices and 'iron_oxide' in indices:
            vegetation = indices['vegetation']
            iron_oxide = indices['iron_oxide']
            exposed_mask = (vegetation < np.percentile(vegetation, 30)) & \
                          (iron_oxide > np.percentile(iron_oxide, 70))
            features['exposed_rock'] = self._mask_to_coordinates(exposed_mask)
        
        return features
    
    def perform_spectral_clustering(self, data: np.ndarray, n_clusters: int = 8) -> np.ndarray:
        """
        Effectue un clustering spectral des données satellitaires
        
        Args:
            data: Données satellitaires (C, H, W)
            n_clusters: Nombre de clusters
            
        Returns:
            Carte de classification
        """
        # Redimensionner les données pour le clustering
        C, H, W = data.shape
        data_reshaped = data.reshape(C, H * W).T
        
        # Appliquer PCA pour réduire la dimensionnalité
        pca = PCA(n_components=min(6, C))
        data_pca = pca.fit_transform(data_reshaped)
        
        # Clustering K-means
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        cluster_labels = kmeans.fit_predict(data_pca)
        
        # Remettre en forme
        cluster_map = cluster_labels.reshape(H, W)
        
        return cluster_map
    
    def detect_lineaments(self, data: np.ndarray) -> List[Tuple]:
        """
        Détecte les linéaments géologiques (failles, fractures)
        
        Args:
            data: Données satellitaires (première bande ou composite)
            
        Returns:
            Liste des linéaments détectés
        """
        if len(data.shape) == 3:
            # Utiliser la première bande ou créer un composite
            gray = np.mean(data, axis=0)
        else:
            gray = data
        
        # Normalisation
        gray = (gray - gray.min()) / (gray.max() - gray.min())
        
        # Détection des contours
        edges = filters.sobel(gray)
        
        # Seuillage pour obtenir les contours principaux
        threshold = np.percentile(edges, 90)
        binary_edges = edges > threshold
        
        # Morphologie pour connecter les segments
        selem = disk(2)
        binary_edges = closing(binary_edges, selem)
        
        # Détection des lignes avec la transformée de Hough
        lines = cv2.HoughLinesP(
            (binary_edges * 255).astype(np.uint8),
            rho=1,
            theta=np.pi/180,
            threshold=50,
            minLineLength=30,
            maxLineGap=10
        )
        
        lineaments = []
        if lines is not None:
            for line in lines:
                x1, y1, x2, y2 = line[0]
                lineaments.append(((x1, y1), (x2, y2)))
        
        return lineaments
    
    def compute_texture_features(self, data: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Calcule les caractéristiques de texture pour l'analyse géologique
        
        Args:
            data: Données satellitaires (première bande)
            
        Returns:
            Dictionnaire des caractéristiques de texture
        """
        if len(data.shape) == 3:
            gray = np.mean(data, axis=0)
        else:
            gray = data
        
        # Normalisation
        gray = (gray - gray.min()) / (gray.max() - gray.min())
        
        texture_features = {}
        
        # Variance locale
        texture_features['variance'] = filters.gaussian(gray**2, sigma=2) - \
                                     filters.gaussian(gray, sigma=2)**2
        
        # Entropie locale
        texture_features['entropy'] = filters.rank.entropy(gray, disk(5))
        
        # Gradient local
        texture_features['gradient'] = np.sqrt(
            filters.sobel_h(gray)**2 + filters.sobel_v(gray)**2
        )
        
        # Uniformité locale
        texture_features['uniformity'] = filters.rank.mean(gray, disk(5))
        
        return texture_features
    
    def _mask_to_coordinates(self, mask: np.ndarray) -> List[Tuple]:
        """
        Convertit un masque booléen en liste de coordonnées
        
        Args:
            mask: Masque booléen 2D
            
        Returns:
            Liste des coordonnées (i, j) où le masque est True
        """
        return list(zip(*np.where(mask)))
    
    def generate_geological_map(self, features: Dict[str, List[Tuple]], 
                              shape: Tuple[int, int]) -> np.ndarray:
        """
        Génère une carte géologique à partir des caractéristiques détectées
        
        Args:
            features: Caractéristiques géologiques détectées
            shape: Forme de la carte (height, width)
            
        Returns:
            Carte géologique
        """
        geological_map = np.zeros(shape, dtype=np.uint8)
        
        # Codes de couleur pour chaque type de caractéristique
        color_codes = {
            'iron_oxide_zones': 1,
            'clay_mineral_zones': 2,
            'carbonate_zones': 3,
            'altered_rock_zones': 4,
            'vegetation_zones': 5,
            'water_bodies': 6,
            'exposed_rock': 7
        }
        
        for feature_name, coordinates in features.items():
            if feature_name in color_codes:
                code = color_codes[feature_name]
                for i, j in coordinates:
                    if 0 <= i < shape[0] and 0 <= j < shape[1]:
                        geological_map[i, j] = code
        
        return geological_map
    
    def generate_satellite_report(self, features: Dict[str, List[Tuple]], 
                                indices: Dict[str, np.ndarray]) -> Dict[str, any]:
        """
        Génère un rapport d'analyse satellitaire
        
        Args:
            features: Caractéristiques géologiques détectées
            indices: Indices spectraux calculés
            
        Returns:
            Rapport d'analyse satellitaire
        """
        report = {
            'summary': {
                'iron_oxide_zones': len(features['iron_oxide_zones']),
                'clay_mineral_zones': len(features['clay_mineral_zones']),
                'carbonate_zones': len(features['carbonate_zones']),
                'altered_rock_zones': len(features['altered_rock_zones']),
                'vegetation_zones': len(features['vegetation_zones']),
                'water_bodies': len(features['water_bodies']),
                'exposed_rock': len(features['exposed_rock'])
            },
            'spectral_analysis': {
                'mean_ndvi': float(np.mean(indices.get('ndvi', [0]))),
                'mean_iron_oxide': float(np.mean(indices.get('iron_oxide', [0]))),
                'mean_clay_minerals': float(np.mean(indices.get('clay_minerals', [0]))),
                'mean_carbonate': float(np.mean(indices.get('carbonate', [0])))
            },
            'confidence_scores': {
                'iron_oxide_detection': min(0.95, len(features['iron_oxide_zones']) / 1000),
                'clay_detection': min(0.90, len(features['clay_mineral_zones']) / 1000),
                'carbonate_detection': min(0.85, len(features['carbonate_zones']) / 1000),
                'alteration_detection': min(0.88, len(features['altered_rock_zones']) / 1000)
            },
            'recommendations': self._generate_satellite_recommendations(features)
        }
        
        return report
    
    def _generate_satellite_recommendations(self, features: Dict[str, List[Tuple]]) -> List[str]:
        """
        Génère des recommandations basées sur l'analyse satellitaire
        
        Args:
            features: Caractéristiques géologiques détectées
            
        Returns:
            Liste des recommandations
        """
        recommendations = []
        
        if len(features['iron_oxide_zones']) > 0:
            recommendations.append("Zones d'oxyde de fer détectées - Potentiel minéral élevé")
        
        if len(features['clay_mineral_zones']) > 0:
            recommendations.append("Minéraux argileux identifiés - Altération hydrothermale possible")
        
        if len(features['altered_rock_zones']) > 0:
            recommendations.append("Roches altérées détectées - Zone d'intérêt pour l'exploration")
        
        if len(features['carbonate_zones']) > 0:
            recommendations.append("Zones carbonatées identifiées - Potentiel pétrolier")
        
        if len(features['exposed_rock']) > 0:
            recommendations.append("Roches exposées détectées - Accès facile pour l'échantillonnage")
        
        return recommendations
    
    def visualize_satellite_analysis(self, data: np.ndarray, indices: Dict[str, np.ndarray], 
                                   features: Dict[str, List[Tuple]]) -> plt.Figure:
        """
        Visualise l'analyse satellitaire
        
        Args:
            data: Données satellitaires
            indices: Indices spectraux
            features: Caractéristiques détectées
            
        Returns:
            Figure matplotlib
        """
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        
        # Image composite RGB
        if data.shape[0] >= 3:
            rgb = np.dstack([data[2], data[1], data[0]])  # R, G, B
            rgb = np.clip(rgb, 0, 1)
            axes[0, 0].imshow(rgb)
            axes[0, 0].set_title('Image Composite RGB')
            axes[0, 0].axis('off')
        
        # NDVI
        if 'ndvi' in indices:
            im1 = axes[0, 1].imshow(indices['ndvi'], cmap='RdYlGn', vmin=-1, vmax=1)
            axes[0, 1].set_title('NDVI')
            plt.colorbar(im1, ax=axes[0, 1])
        
        # Iron Oxide Index
        if 'iron_oxide' in indices:
            im2 = axes[0, 2].imshow(indices['iron_oxide'], cmap='Reds')
            axes[0, 2].set_title('Iron Oxide Index')
            plt.colorbar(im2, ax=axes[0, 2])
        
        # Clay Minerals
        if 'clay_minerals' in indices:
            im3 = axes[1, 0].imshow(indices['clay_minerals'], cmap='Blues')
            axes[1, 0].set_title('Clay Minerals Index')
            plt.colorbar(im3, ax=axes[1, 0])
        
        # Carte géologique
        geological_map = self.generate_geological_map(features, data.shape[1:])
        im4 = axes[1, 1].imshow(geological_map, cmap='tab10')
        axes[1, 1].set_title('Carte Géologique')
        plt.colorbar(im4, ax=axes[1, 1])
        
        # Statistiques des caractéristiques
        feature_counts = {k: len(v) for k, v in features.items()}
        axes[1, 2].bar(range(len(feature_counts)), list(feature_counts.values()))
        axes[1, 2].set_title('Nombre de Caractéristiques')
        axes[1, 2].set_xticks(range(len(feature_counts)))
        axes[1, 2].set_xticklabels(list(feature_counts.keys()), rotation=45)
        
        plt.tight_layout()
        return fig
