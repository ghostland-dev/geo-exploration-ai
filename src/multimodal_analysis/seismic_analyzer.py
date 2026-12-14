"""
Analyseur de données sismiques pour l'exploration géologique
Traite les données sismiques 2D/3D et extrait des caractéristiques géologiques
"""

import numpy as np
import pandas as pd
import segyio
import obspy
from typing import Dict, List, Tuple, Optional, Union
from pathlib import Path
import matplotlib.pyplot as plt
from scipy import signal
from scipy.ndimage import gaussian_filter
import logging

logger = logging.getLogger(__name__)

class SeismicAnalyzer:
    """
    Analyseur de données sismiques pour l'exploration géologique et minière
    """
    
    def __init__(self, sample_rate: float = 0.004):
        """
        Initialise l'analyseur sismique
        
        Args:
            sample_rate: Taux d'échantillonnage temporel en secondes
        """
        self.sample_rate = sample_rate
        self.seismic_data = None
        self.attributes = {}
        
    def load_seismic_data(self, file_path: Union[str, Path]) -> np.ndarray:
        """
        Charge les données sismiques depuis un fichier SEG-Y
        
        Args:
            file_path: Chemin vers le fichier SEG-Y
            
        Returns:
            Array numpy contenant les données sismiques
        """
        try:
            with segyio.open(file_path, mode='r') as segyfile:
                # Lecture des données sismiques
                self.seismic_data = segyio.tools.cube(segyfile)
                logger.info(f"Données sismiques chargées: {self.seismic_data.shape}")
                return self.seismic_data
        except Exception as e:
            logger.error(f"Erreur lors du chargement des données sismiques: {e}")
            raise
    
    def preprocess_seismic(self, data: np.ndarray) -> np.ndarray:
        """
        Prétraitement des données sismiques
        
        Args:
            data: Données sismiques brutes
            
        Returns:
            Données sismiques prétraitées
        """
        # Normalisation
        data_normalized = (data - np.mean(data)) / np.std(data)
        
        # Filtrage passe-bas pour réduire le bruit
        data_filtered = gaussian_filter(data_normalized, sigma=1.0)
        
        # Correction de gain
        data_gain_corrected = self._apply_gain_correction(data_filtered)
        
        return data_gain_corrected
    
    def _apply_gain_correction(self, data: np.ndarray) -> np.ndarray:
        """
        Applique une correction de gain temporelle
        
        Args:
            data: Données sismiques
            
        Returns:
            Données avec correction de gain
        """
        # Gain exponentiel pour compenser l'atténuation
        time_samples = np.arange(data.shape[0]) * self.sample_rate
        gain = np.exp(time_samples * 0.5)  # Facteur de gain exponentiel
        gain = gain.reshape(-1, 1, 1)  # Reshape pour broadcasting
        
        return data * gain
    
    def extract_seismic_attributes(self, data: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Extrait les attributs sismiques pour l'analyse géologique
        
        Args:
            data: Données sismiques prétraitées
            
        Returns:
            Dictionnaire contenant les attributs sismiques
        """
        attributes = {}
        
        # Enveloppe sismique
        attributes['envelope'] = np.abs(signal.hilbert(data, axis=0))
        
        # Fréquence instantanée
        attributes['instantaneous_frequency'] = self._compute_instantaneous_frequency(data)
        
        # Phase instantanée
        attributes['instantaneous_phase'] = np.angle(signal.hilbert(data, axis=0))
        
        # Amplitude RMS
        attributes['rms_amplitude'] = self._compute_rms_amplitude(data)
        
        # Cohérence
        attributes['coherence'] = self._compute_coherence(data)
        
        # Variance
        attributes['variance'] = np.var(data, axis=0)
        
        # Gradient
        attributes['gradient'] = np.gradient(data, axis=0)
        
        self.attributes = attributes
        return attributes
    
    def _compute_instantaneous_frequency(self, data: np.ndarray) -> np.ndarray:
        """
        Calcule la fréquence instantanée
        
        Args:
            data: Données sismiques
            
        Returns:
            Fréquence instantanée
        """
        analytic_signal = signal.hilbert(data, axis=0)
        phase = np.unwrap(np.angle(analytic_signal), axis=0)
        instantaneous_freq = np.diff(phase, axis=0) / (2.0 * np.pi * self.sample_rate)
        
        # Padding pour maintenir la même forme
        instantaneous_freq = np.pad(instantaneous_freq, ((0, 1), (0, 0), (0, 0)), mode='edge')
        
        return instantaneous_freq
    
    def _compute_rms_amplitude(self, data: np.ndarray, window_size: int = 5) -> np.ndarray:
        """
        Calcule l'amplitude RMS dans une fenêtre glissante
        
        Args:
            data: Données sismiques
            window_size: Taille de la fenêtre
            
        Returns:
            Amplitude RMS
        """
        rms = np.zeros_like(data)
        half_window = window_size // 2
        
        for i in range(data.shape[0]):
            start_idx = max(0, i - half_window)
            end_idx = min(data.shape[0], i + half_window + 1)
            rms[i] = np.sqrt(np.mean(data[start_idx:end_idx]**2, axis=0))
        
        return rms
    
    def _compute_coherence(self, data: np.ndarray, window_size: int = 3) -> np.ndarray:
        """
        Calcule la cohérence sismique
        
        Args:
            data: Données sismiques
            window_size: Taille de la fenêtre
            
        Returns:
            Cohérence sismique
        """
        coherence = np.zeros_like(data)
        half_window = window_size // 2
        
        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                for k in range(data.shape[2]):
                    # Fenêtre 3D autour du point
                    i_start = max(0, i - half_window)
                    i_end = min(data.shape[0], i + half_window + 1)
                    j_start = max(0, j - half_window)
                    j_end = min(data.shape[1], j + half_window + 1)
                    k_start = max(0, k - half_window)
                    k_end = min(data.shape[2], k + half_window + 1)
                    
                    window_data = data[i_start:i_end, j_start:j_end, k_start:k_end]
                    if window_data.size > 1:
                        coherence[i, j, k] = np.corrcoef(window_data.flatten())[0, 1] if window_data.size > 1 else 1.0
        
        return np.nan_to_num(coherence)
    
    def detect_geological_features(self, attributes: Dict[str, np.ndarray]) -> Dict[str, List[Tuple]]:
        """
        Détecte les caractéristiques géologiques dans les attributs sismiques
        
        Args:
            attributes: Dictionnaire des attributs sismiques
            
        Returns:
            Dictionnaire des caractéristiques détectées
        """
        features = {
            'faults': [],
            'channels': [],
            'salt_domes': [],
            'reservoirs': []
        }
        
        # Détection des failles (discontinuités dans la cohérence)
        coherence = attributes.get('coherence', np.ones_like(list(attributes.values())[0]))
        fault_threshold = np.percentile(coherence, 20)  # 20% des valeurs les plus faibles
        fault_mask = coherence < fault_threshold
        
        # Détection des canaux (variations dans l'amplitude RMS)
        rms = attributes.get('rms_amplitude', np.zeros_like(list(attributes.values())[0]))
        rms_threshold = np.percentile(rms, 80)  # 80% des valeurs les plus élevées
        channel_mask = rms > rms_threshold
        
        # Détection des dômes de sel (faible cohérence et forte amplitude)
        salt_mask = (coherence < fault_threshold) & (rms > rms_threshold)
        
        # Détection des réservoirs (forte amplitude et cohérence modérée)
        reservoir_mask = (rms > np.percentile(rms, 70)) & (coherence > np.percentile(coherence, 30))
        
        # Conversion des masques en coordonnées
        features['faults'] = self._mask_to_coordinates(fault_mask)
        features['channels'] = self._mask_to_coordinates(channel_mask)
        features['salt_domes'] = self._mask_to_coordinates(salt_mask)
        features['reservoirs'] = self._mask_to_coordinates(reservoir_mask)
        
        return features
    
    def _mask_to_coordinates(self, mask: np.ndarray) -> List[Tuple]:
        """
        Convertit un masque booléen en liste de coordonnées
        
        Args:
            mask: Masque booléen 3D
            
        Returns:
            Liste des coordonnées (i, j, k) où le masque est True
        """
        return list(zip(*np.where(mask)))
    
    def generate_seismic_report(self, features: Dict[str, List[Tuple]]) -> Dict[str, any]:
        """
        Génère un rapport d'analyse sismique
        
        Args:
            features: Caractéristiques géologiques détectées
            
        Returns:
            Rapport d'analyse sismique
        """
        report = {
            'summary': {
                'total_faults': len(features['faults']),
                'total_channels': len(features['channels']),
                'total_salt_domes': len(features['salt_domes']),
                'total_reservoirs': len(features['reservoirs'])
            },
            'confidence_scores': {
                'fault_detection': min(0.95, len(features['faults']) / 1000),
                'reservoir_detection': min(0.90, len(features['reservoirs']) / 500),
                'salt_dome_detection': min(0.85, len(features['salt_domes']) / 200)
            },
            'recommendations': self._generate_recommendations(features)
        }
        
        return report
    
    def _generate_recommendations(self, features: Dict[str, List[Tuple]]) -> List[str]:
        """
        Génère des recommandations basées sur l'analyse sismique
        
        Args:
            features: Caractéristiques géologiques détectées
            
        Returns:
            Liste des recommandations
        """
        recommendations = []
        
        if len(features['reservoirs']) > 0:
            recommendations.append("Zones de réservoir potentiel identifiées - Forage recommandé")
        
        if len(features['faults']) > 50:
            recommendations.append("Nombreuses failles détectées - Risque géologique élevé")
        
        if len(features['salt_domes']) > 0:
            recommendations.append("Dômes de sel détectés - Structure géologique complexe")
        
        if len(features['channels']) > 0:
            recommendations.append("Canaux sédimentaires identifiés - Potentiel de piégeage")
        
        return recommendations
    
    def visualize_seismic_data(self, data: np.ndarray, slice_index: int = None, 
                             attribute: str = 'amplitude') -> plt.Figure:
        """
        Visualise les données sismiques
        
        Args:
            data: Données sismiques
            slice_index: Index de la coupe à visualiser
            attribute: Attribut à visualiser
            
        Returns:
            Figure matplotlib
        """
        if slice_index is None:
            slice_index = data.shape[0] // 2
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Coupe temporelle
        axes[0, 0].imshow(data[slice_index, :, :].T, aspect='auto', cmap='seismic')
        axes[0, 0].set_title(f'Coupe temporelle à t={slice_index}')
        axes[0, 0].set_xlabel('Position X')
        axes[0, 0].set_ylabel('Position Y')
        
        # Coupe horizontale
        axes[0, 1].imshow(data[:, :, data.shape[2]//2].T, aspect='auto', cmap='seismic')
        axes[0, 1].set_title('Coupe horizontale')
        axes[0, 1].set_xlabel('Position X')
        axes[0, 1].set_ylabel('Temps')
        
        # Profil sismique
        axes[1, 0].plot(data[:, data.shape[1]//2, data.shape[2]//2])
        axes[1, 0].set_title('Profil sismique central')
        axes[1, 0].set_xlabel('Temps')
        axes[1, 0].set_ylabel('Amplitude')
        
        # Histogramme des amplitudes
        axes[1, 1].hist(data.flatten(), bins=100, alpha=0.7)
        axes[1, 1].set_title('Distribution des amplitudes')
        axes[1, 1].set_xlabel('Amplitude')
        axes[1, 1].set_ylabel('Fréquence')
        
        plt.tight_layout()
        return fig
