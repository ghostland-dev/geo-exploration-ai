"""
Analyseur de données géophysiques pour l'exploration géologique
Traite les données magnétiques, gravimétriques et électromagnétiques
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional, Union
from pathlib import Path
import matplotlib.pyplot as plt
from scipy import interpolate
from scipy.ndimage import gaussian_filter
import logging

logger = logging.getLogger(__name__)

class GeophysicalAnalyzer:
    """
    Analyseur de données géophysiques pour l'exploration géologique et minière
    """
    
    def __init__(self):
        """
        Initialise l'analyseur géophysique
        """
        self.magnetic_data = None
        self.gravity_data = None
        self.em_data = None
        self.processed_data = {}
        
    def load_magnetic_data(self, file_path: Union[str, Path]) -> np.ndarray:
        """
        Charge les données magnétiques depuis un fichier
        
        Args:
            file_path: Chemin vers le fichier de données magnétiques
            
        Returns:
            Array numpy contenant les données magnétiques
        """
        try:
            if str(file_path).endswith('.csv'):
                df = pd.read_csv(file_path)
                # Assumer que les colonnes sont x, y, magnetic_field
                coords = df[['x', 'y']].values
                values = df['magnetic_field'].values
                
                # Créer une grille régulière
                x_unique = np.unique(coords[:, 0])
                y_unique = np.unique(coords[:, 1])
                X, Y = np.meshgrid(x_unique, y_unique)
                
                # Interpolation sur la grille
                points = coords
                grid_points = np.column_stack([X.ravel(), Y.ravel()])
                magnetic_grid = interpolate.griddata(points, values, grid_points, method='cubic')
                self.magnetic_data = magnetic_grid.reshape(X.shape)
                
            else:
                # Chargement direct d'un array numpy
                self.magnetic_data = np.load(file_path)
                
            logger.info(f"Données magnétiques chargées: {self.magnetic_data.shape}")
            return self.magnetic_data
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement des données magnétiques: {e}")
            raise
    
    def load_gravity_data(self, file_path: Union[str, Path]) -> np.ndarray:
        """
        Charge les données gravimétriques depuis un fichier
        
        Args:
            file_path: Chemin vers le fichier de données gravimétriques
            
        Returns:
            Array numpy contenant les données gravimétriques
        """
        try:
            if str(file_path).endswith('.csv'):
                df = pd.read_csv(file_path)
                coords = df[['x', 'y']].values
                values = df['gravity_anomaly'].values
                
                # Créer une grille régulière
                x_unique = np.unique(coords[:, 0])
                y_unique = np.unique(coords[:, 1])
                X, Y = np.meshgrid(x_unique, y_unique)
                
                # Interpolation sur la grille
                points = coords
                grid_points = np.column_stack([X.ravel(), Y.ravel()])
                gravity_grid = interpolate.griddata(points, values, grid_points, method='cubic')
                self.gravity_data = gravity_grid.reshape(X.shape)
                
            else:
                self.gravity_data = np.load(file_path)
                
            logger.info(f"Données gravimétriques chargées: {self.gravity_data.shape}")
            return self.gravity_data
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement des données gravimétriques: {e}")
            raise
    
    def load_em_data(self, file_path: Union[str, Path]) -> Dict[str, np.ndarray]:
        """
        Charge les données électromagnétiques depuis un fichier
        
        Args:
            file_path: Chemin vers le fichier de données EM
            
        Returns:
            Dictionnaire contenant les données EM par fréquence
        """
        try:
            if str(file_path).endswith('.csv'):
                df = pd.read_csv(file_path)
                self.em_data = {}
                
                # Grouper par fréquence
                for freq in df['frequency'].unique():
                    freq_data = df[df['frequency'] == freq]
                    coords = freq_data[['x', 'y']].values
                    values = freq_data['apparent_resistivity'].values
                    
                    # Créer une grille régulière
                    x_unique = np.unique(coords[:, 0])
                    y_unique = np.unique(coords[:, 1])
                    X, Y = np.meshgrid(x_unique, y_unique)
                    
                    # Interpolation
                    points = coords
                    grid_points = np.column_stack([X.ravel(), Y.ravel()])
                    em_grid = interpolate.griddata(points, values, grid_points, method='cubic')
                    self.em_data[freq] = em_grid.reshape(X.shape)
                    
            else:
                self.em_data = np.load(file_path, allow_pickle=True).item()
                
            logger.info(f"Données EM chargées: {len(self.em_data)} fréquences")
            return self.em_data
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement des données EM: {e}")
            raise
    
    def process_magnetic_data(self, data: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Traite les données magnétiques pour extraire des informations géologiques
        
        Args:
            data: Données magnétiques brutes
            
        Returns:
            Dictionnaire des données traitées
        """
        processed = {}
        
        # Correction du champ magnétique terrestre
        processed['reduced_to_pole'] = self._reduce_to_pole(data)
        
        # Calcul du gradient horizontal
        processed['horizontal_gradient'] = self._compute_horizontal_gradient(data)
        
        # Calcul du gradient vertical
        processed['vertical_gradient'] = self._compute_vertical_gradient(data)
        
        # Calcul de l'analytical signal
        processed['analytical_signal'] = self._compute_analytical_signal(data)
        
        # Filtrage passe-haut pour mettre en évidence les sources peu profondes
        processed['high_pass'] = self._high_pass_filter(data)
        
        # Filtrage passe-bas pour les sources profondes
        processed['low_pass'] = self._low_pass_filter(data)
        
        self.processed_data['magnetic'] = processed
        return processed
    
    def process_gravity_data(self, data: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Traite les données gravimétriques pour extraire des informations géologiques
        
        Args:
            data: Données gravimétriques brutes
            
        Returns:
            Dictionnaire des données traitées
        """
        processed = {}
        
        # Calcul du gradient horizontal
        processed['horizontal_gradient'] = self._compute_horizontal_gradient(data)
        
        # Calcul du gradient vertical
        processed['vertical_gradient'] = self._compute_vertical_gradient(data)
        
        # Calcul de la dérivée seconde verticale
        processed['second_vertical_derivative'] = self._compute_second_vertical_derivative(data)
        
        # Filtrage pour différentes profondeurs
        processed['shallow_sources'] = self._high_pass_filter(data)
        processed['deep_sources'] = self._low_pass_filter(data)
        
        # Calcul de l'anomalie de Bouguer
        processed['bouguer_anomaly'] = self._compute_bouguer_anomaly(data)
        
        self.processed_data['gravity'] = processed
        return processed
    
    def process_em_data(self, data: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
        """
        Traite les données électromagnétiques
        
        Args:
            data: Dictionnaire des données EM par fréquence
            
        Returns:
            Dictionnaire des données traitées
        """
        processed = {}
        
        # Calcul de la résistivité apparente moyenne
        resistivities = list(data.values())
        processed['mean_resistivity'] = np.mean(resistivities, axis=0)
        
        # Calcul de la variation de résistivité avec la fréquence
        processed['resistivity_variation'] = np.std(resistivities, axis=0)
        
        # Détection des conducteurs
        processed['conductors'] = self._detect_conductors(data)
        
        # Détection des résistances
        processed['resistors'] = self._detect_resistors(data)
        
        self.processed_data['em'] = processed
        return processed
    
    def _reduce_to_pole(self, data: np.ndarray, inclination: float = 60.0, 
                       declination: float = 0.0) -> np.ndarray:
        """
        Réduit les données magnétiques au pôle magnétique
        
        Args:
            data: Données magnétiques
            inclination: Inclinaison magnétique en degrés
            declination: Déclinaison magnétique en degrés
            
        Returns:
            Données réduites au pôle
        """
        # Transformation de Fourier 2D
        fft_data = np.fft.fft2(data)
        
        # Calcul des fréquences spatiales
        rows, cols = data.shape
        kx = np.fft.fftfreq(cols)
        ky = np.fft.fftfreq(rows)
        KX, KY = np.meshgrid(kx, ky)
        
        # Calcul de l'angle d'inclinaison
        theta = np.radians(inclination)
        phi = np.radians(declination)
        
        # Facteur de réduction au pôle
        reduction_factor = np.cos(theta) + 1j * np.sin(theta) * np.cos(phi)
        
        # Application de la transformation
        reduced_fft = fft_data * reduction_factor
        
        # Transformation inverse
        reduced_data = np.real(np.fft.ifft2(reduced_fft))
        
        return reduced_data
    
    def _compute_horizontal_gradient(self, data: np.ndarray) -> np.ndarray:
        """
        Calcule le gradient horizontal
        
        Args:
            data: Données 2D
            
        Returns:
            Gradient horizontal
        """
        grad_x = np.gradient(data, axis=1)
        grad_y = np.gradient(data, axis=0)
        return np.sqrt(grad_x**2 + grad_y**2)
    
    def _compute_vertical_gradient(self, data: np.ndarray) -> np.ndarray:
        """
        Calcule le gradient vertical (approximation par dérivée seconde)
        
        Args:
            data: Données 2D
            
        Returns:
            Gradient vertical
        """
        # Approximation du gradient vertical par la dérivée seconde horizontale
        grad_xx = np.gradient(np.gradient(data, axis=1), axis=1)
        grad_yy = np.gradient(np.gradient(data, axis=0), axis=0)
        return grad_xx + grad_yy
    
    def _compute_second_vertical_derivative(self, data: np.ndarray) -> np.ndarray:
        """
        Calcule la dérivée seconde verticale
        
        Args:
            data: Données 2D
            
        Returns:
            Dérivée seconde verticale
        """
        # Approximation par la dérivée seconde horizontale
        grad_xx = np.gradient(np.gradient(data, axis=1), axis=1)
        grad_yy = np.gradient(np.gradient(data, axis=0), axis=0)
        return grad_xx + grad_yy
    
    def _compute_analytical_signal(self, data: np.ndarray) -> np.ndarray:
        """
        Calcule le signal analytique
        
        Args:
            data: Données magnétiques
            
        Returns:
            Signal analytique
        """
        grad_x = np.gradient(data, axis=1)
        grad_y = np.gradient(data, axis=0)
        grad_z = self._compute_vertical_gradient(data)
        
        return np.sqrt(grad_x**2 + grad_y**2 + grad_z**2)
    
    def _high_pass_filter(self, data: np.ndarray, cutoff: float = 0.1) -> np.ndarray:
        """
        Applique un filtre passe-haut
        
        Args:
            data: Données à filtrer
            cutoff: Fréquence de coupure normalisée
            
        Returns:
            Données filtrées
        """
        fft_data = np.fft.fft2(data)
        rows, cols = data.shape
        
        # Créer un masque passe-haut
        kx = np.fft.fftfreq(cols)
        ky = np.fft.fftfreq(rows)
        KX, KY = np.meshgrid(kx, ky)
        k_magnitude = np.sqrt(KX**2 + KY**2)
        
        high_pass_mask = k_magnitude > cutoff
        filtered_fft = fft_data * high_pass_mask
        
        return np.real(np.fft.ifft2(filtered_fft))
    
    def _low_pass_filter(self, data: np.ndarray, cutoff: float = 0.1) -> np.ndarray:
        """
        Applique un filtre passe-bas
        
        Args:
            data: Données à filtrer
            cutoff: Fréquence de coupure normalisée
            
        Returns:
            Données filtrées
        """
        fft_data = np.fft.fft2(data)
        rows, cols = data.shape
        
        # Créer un masque passe-bas
        kx = np.fft.fftfreq(cols)
        ky = np.fft.fftfreq(rows)
        KX, KY = np.meshgrid(kx, ky)
        k_magnitude = np.sqrt(KX**2 + KY**2)
        
        low_pass_mask = k_magnitude <= cutoff
        filtered_fft = fft_data * low_pass_mask
        
        return np.real(np.fft.ifft2(filtered_fft))
    
    def _compute_bouguer_anomaly(self, data: np.ndarray, 
                                density_contrast: float = 2.67) -> np.ndarray:
        """
        Calcule l'anomalie de Bouguer
        
        Args:
            data: Données gravimétriques
            density_contrast: Contraste de densité
            
        Returns:
            Anomalie de Bouguer
        """
        # Correction de Bouguer simple (approximation)
        bouguer_correction = 2 * np.pi * 6.67e-11 * density_contrast * 1000  # 1000m d'épaisseur
        return data - bouguer_correction
    
    def _detect_conductors(self, data: Dict[str, np.ndarray], 
                          threshold: float = 0.1) -> np.ndarray:
        """
        Détecte les conducteurs dans les données EM
        
        Args:
            data: Données EM par fréquence
            threshold: Seuil de conductivité
            
        Returns:
            Masque des conducteurs
        """
        resistivities = list(data.values())
        mean_resistivity = np.mean(resistivities, axis=0)
        return mean_resistivity < threshold
    
    def _detect_resistors(self, data: Dict[str, np.ndarray], 
                         threshold: float = 100.0) -> np.ndarray:
        """
        Détecte les résistances dans les données EM
        
        Args:
            data: Données EM par fréquence
            threshold: Seuil de résistivité
            
        Returns:
            Masque des résistances
        """
        resistivities = list(data.values())
        mean_resistivity = np.mean(resistivities, axis=0)
        return mean_resistivity > threshold
    
    def detect_geological_structures(self, processed_data: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, List[Tuple]]:
        """
        Détecte les structures géologiques à partir des données géophysiques traitées
        
        Args:
            processed_data: Données géophysiques traitées
            
        Returns:
            Dictionnaire des structures détectées
        """
        structures = {
            'magnetic_anomalies': [],
            'gravity_anomalies': [],
            'conductive_zones': [],
            'resistive_zones': [],
            'faults': [],
            'intrusions': []
        }
        
        # Détection des anomalies magnétiques
        if 'magnetic' in processed_data:
            magnetic = processed_data['magnetic']
            analytical_signal = magnetic.get('analytical_signal', np.zeros((100, 100)))
            anomaly_threshold = np.percentile(analytical_signal, 90)
            structures['magnetic_anomalies'] = self._mask_to_coordinates(
                analytical_signal > anomaly_threshold
            )
        
        # Détection des anomalies gravimétriques
        if 'gravity' in processed_data:
            gravity = processed_data['gravity']
            bouguer = gravity.get('bouguer_anomaly', np.zeros((100, 100)))
            anomaly_threshold = np.percentile(np.abs(bouguer), 90)
            structures['gravity_anomalies'] = self._mask_to_coordinates(
                np.abs(bouguer) > anomaly_threshold
            )
        
        # Détection des zones conductrices
        if 'em' in processed_data:
            em = processed_data['em']
            conductors = em.get('conductors', np.zeros((100, 100), dtype=bool))
            structures['conductive_zones'] = self._mask_to_coordinates(conductors)
            
            resistors = em.get('resistors', np.zeros((100, 100), dtype=bool))
            structures['resistive_zones'] = self._mask_to_coordinates(resistors)
        
        # Détection des failles (gradients élevés)
        if 'magnetic' in processed_data:
            magnetic = processed_data['magnetic']
            horizontal_grad = magnetic.get('horizontal_gradient', np.zeros((100, 100)))
            fault_threshold = np.percentile(horizontal_grad, 95)
            structures['faults'] = self._mask_to_coordinates(
                horizontal_grad > fault_threshold
            )
        
        return structures
    
    def _mask_to_coordinates(self, mask: np.ndarray) -> List[Tuple]:
        """
        Convertit un masque booléen en liste de coordonnées
        
        Args:
            mask: Masque booléen 2D
            
        Returns:
            Liste des coordonnées (i, j) où le masque est True
        """
        return list(zip(*np.where(mask)))
    
    def generate_geophysical_report(self, structures: Dict[str, List[Tuple]]) -> Dict[str, any]:
        """
        Génère un rapport d'analyse géophysique
        
        Args:
            structures: Structures géologiques détectées
            
        Returns:
            Rapport d'analyse géophysique
        """
        report = {
            'summary': {
                'magnetic_anomalies': len(structures['magnetic_anomalies']),
                'gravity_anomalies': len(structures['gravity_anomalies']),
                'conductive_zones': len(structures['conductive_zones']),
                'resistive_zones': len(structures['resistive_zones']),
                'faults': len(structures['faults']),
                'intrusions': len(structures['intrusions'])
            },
            'confidence_scores': {
                'magnetic_analysis': min(0.95, len(structures['magnetic_anomalies']) / 100),
                'gravity_analysis': min(0.90, len(structures['gravity_anomalies']) / 100),
                'em_analysis': min(0.85, (len(structures['conductive_zones']) + len(structures['resistive_zones'])) / 50)
            },
            'recommendations': self._generate_geophysical_recommendations(structures)
        }
        
        return report
    
    def _generate_geophysical_recommendations(self, structures: Dict[str, List[Tuple]]) -> List[str]:
        """
        Génère des recommandations basées sur l'analyse géophysique
        
        Args:
            structures: Structures géologiques détectées
            
        Returns:
            Liste des recommandations
        """
        recommendations = []
        
        if len(structures['magnetic_anomalies']) > 0:
            recommendations.append("Anomalies magnétiques détectées - Potentiel minéral")
        
        if len(structures['conductive_zones']) > 0:
            recommendations.append("Zones conductrices identifiées - Cibles pour l'exploration")
        
        if len(structures['faults']) > 10:
            recommendations.append("Nombreuses failles détectées - Structure géologique complexe")
        
        if len(structures['gravity_anomalies']) > 0:
            recommendations.append("Anomalies gravimétriques présentes - Variation de densité du sous-sol")
        
        return recommendations
    
    def visualize_geophysical_data(self, data: np.ndarray, title: str = "Données géophysiques") -> plt.Figure:
        """
        Visualise les données géophysiques
        
        Args:
            data: Données géophysiques
            title: Titre du graphique
            
        Returns:
            Figure matplotlib
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Carte des données
        im1 = ax1.imshow(data, cmap='RdBu_r', aspect='auto')
        ax1.set_title(f'{title} - Carte')
        ax1.set_xlabel('Position X')
        ax1.set_ylabel('Position Y')
        plt.colorbar(im1, ax=ax1)
        
        # Profil des données
        profile = data[data.shape[0]//2, :]
        ax2.plot(profile)
        ax2.set_title(f'{title} - Profil central')
        ax2.set_xlabel('Position X')
        ax2.set_ylabel('Valeur')
        ax2.grid(True)
        
        plt.tight_layout()
        return fig
