"""
Fusion multimodale pour l'exploration géologique
Combine les analyses sismiques, géophysiques, satellitaires et textuelles
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional, Union, Any
import logging
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import matplotlib.pyplot as plt
from scipy.spatial.distance import pdist, squareform
from scipy.cluster.hierarchy import linkage, dendrogram

logger = logging.getLogger(__name__)

class MultimodalFusion:
    """
    Système de fusion multimodale pour l'exploration géologique et minière
    """
    
    def __init__(self, fusion_method: str = "ensemble"):
        """
        Initialise le système de fusion multimodale
        
        Args:
            fusion_method: Méthode de fusion ("ensemble", "neural", "hierarchical")
        """
        self.fusion_method = fusion_method
        self.scaler = StandardScaler()
        self.pca = PCA(n_components=0.95)  # Conserver 95% de la variance
        self.fusion_model = None
        self.feature_importance = {}
        
    def fuse_seismic_geophysical(self, seismic_features: Dict[str, np.ndarray], 
                                geophysical_features: Dict[str, np.ndarray]) -> np.ndarray:
        """
        Fusionne les caractéristiques sismiques et géophysiques
        
        Args:
            seismic_features: Caractéristiques sismiques
            geophysical_features: Caractéristiques géophysiques
            
        Returns:
            Caractéristiques fusionnées
        """
        fused_features = []
        
        # Normalisation et concaténation des caractéristiques sismiques
        seismic_arrays = []
        for key, value in seismic_features.items():
            if isinstance(value, np.ndarray):
                # Redimensionner à 2D si nécessaire
                if value.ndim > 2:
                    value = value.reshape(value.shape[0], -1)
                seismic_arrays.append(value)
        
        if seismic_arrays:
            seismic_concat = np.concatenate(seismic_arrays, axis=1)
            fused_features.append(seismic_concat)
        
        # Normalisation et concaténation des caractéristiques géophysiques
        geophysical_arrays = []
        for key, value in geophysical_features.items():
            if isinstance(value, np.ndarray):
                if value.ndim > 2:
                    value = value.reshape(value.shape[0], -1)
                geophysical_arrays.append(value)
        
        if geophysical_arrays:
            geophysical_concat = np.concatenate(geophysical_arrays, axis=1)
            fused_features.append(geophysical_concat)
        
        # Fusion des caractéristiques
        if fused_features:
            # Ajuster les dimensions pour la concaténation
            min_samples = min(arr.shape[0] for arr in fused_features)
            adjusted_features = [arr[:min_samples] for arr in fused_features]
            fused_array = np.concatenate(adjusted_features, axis=1)
        else:
            fused_array = np.array([])
        
        return fused_array
    
    def fuse_satellite_text(self, satellite_features: Dict[str, np.ndarray], 
                           text_features: Dict[str, Any]) -> np.ndarray:
        """
        Fusionne les caractéristiques satellitaires et textuelles
        
        Args:
            satellite_features: Caractéristiques satellitaires
            text_features: Caractéristiques textuelles
            
        Returns:
            Caractéristiques fusionnées
        """
        fused_features = []
        
        # Traitement des caractéristiques satellitaires
        satellite_arrays = []
        for key, value in satellite_features.items():
            if isinstance(value, np.ndarray):
                if value.ndim > 2:
                    value = value.reshape(value.shape[0], -1)
                satellite_arrays.append(value)
        
        if satellite_arrays:
            satellite_concat = np.concatenate(satellite_arrays, axis=1)
            fused_features.append(satellite_concat)
        
        # Traitement des caractéristiques textuelles
        if 'embeddings' in text_features:
            text_embeddings = text_features['embeddings']
            if isinstance(text_embeddings, np.ndarray):
                fused_features.append(text_embeddings)
        
        # Ajout des concepts géologiques comme caractéristiques
        if 'concepts' in text_features:
            concepts = text_features['concepts']
            if isinstance(concepts, dict):
                concept_vector = np.array(list(concepts.values()))
                # Répéter pour correspondre aux autres caractéristiques
                if fused_features:
                    concept_vector = np.tile(concept_vector, (fused_features[0].shape[0], 1))
                fused_features.append(concept_vector)
        
        # Fusion des caractéristiques
        if fused_features:
            min_samples = min(arr.shape[0] for arr in fused_features)
            adjusted_features = [arr[:min_samples] for arr in fused_features]
            fused_array = np.concatenate(adjusted_features, axis=1)
        else:
            fused_array = np.array([])
        
        return fused_array
    
    def create_multimodal_features(self, seismic_data: Dict[str, np.ndarray],
                                 geophysical_data: Dict[str, np.ndarray],
                                 satellite_data: Dict[str, np.ndarray],
                                 text_data: Dict[str, Any]) -> np.ndarray:
        """
        Crée un ensemble de caractéristiques multimodales complet
        
        Args:
            seismic_data: Données sismiques
            geophysical_data: Données géophysiques
            satellite_data: Données satellitaires
            text_data: Données textuelles
            
        Returns:
            Caractéristiques multimodales fusionnées
        """
        all_features = []
        
        # Fusion sismique-géophysique
        seismic_geophysical = self.fuse_seismic_geophysical(seismic_data, geophysical_data)
        if seismic_geophysical.size > 0:
            all_features.append(seismic_geophysical)
        
        # Fusion satellite-texte
        satellite_text = self.fuse_satellite_text(satellite_data, text_data)
        if satellite_text.size > 0:
            all_features.append(satellite_text)
        
        # Fusion finale
        if all_features:
            # Ajuster les dimensions
            min_samples = min(arr.shape[0] for arr in all_features)
            adjusted_features = [arr[:min_samples] for arr in all_features]
            multimodal_features = np.concatenate(adjusted_features, axis=1)
        else:
            multimodal_features = np.array([])
        
        return multimodal_features
    
    def train_fusion_model(self, features: np.ndarray, labels: np.ndarray = None,
                          task_type: str = "classification") -> None:
        """
        Entraîne le modèle de fusion
        
        Args:
            features: Caractéristiques multimodales
            labels: Labels pour l'entraînement supervisé
            task_type: Type de tâche ("classification", "clustering", "regression")
        """
        if features.size == 0:
            logger.warning("Aucune caractéristique disponible pour l'entraînement")
            return
        
        # Normalisation des caractéristiques
        features_scaled = self.scaler.fit_transform(features)
        
        # Réduction de dimensionnalité
        features_pca = self.pca.fit_transform(features_scaled)
        
        if self.fusion_method == "ensemble":
            if task_type == "classification" and labels is not None:
                self.fusion_model = RandomForestClassifier(
                    n_estimators=100,
                    random_state=42,
                    n_jobs=-1
                )
                self.fusion_model.fit(features_pca, labels)
                
                # Importance des caractéristiques
                self.feature_importance = dict(zip(
                    range(features_pca.shape[1]),
                    self.fusion_model.feature_importances_
                ))
                
            elif task_type == "regression" and labels is not None:
                self.fusion_model = RandomForestRegressor(
                    n_estimators=100,
                    random_state=42,
                    n_jobs=-1
                )
                self.fusion_model.fit(features_pca, labels)
                
                self.feature_importance = dict(zip(
                    range(features_pca.shape[1]),
                    self.fusion_model.feature_importances_
                ))
                
            elif task_type == "clustering":
                # Clustering hiérarchique
                self.fusion_model = DBSCAN(eps=0.5, min_samples=5)
                cluster_labels = self.fusion_model.fit_predict(features_pca)
                
                # Calcul du score de silhouette
                if len(set(cluster_labels)) > 1:
                    silhouette_avg = silhouette_score(features_pca, cluster_labels)
                    logger.info(f"Score de silhouette: {silhouette_avg:.3f}")
        
        elif self.fusion_method == "neural":
            self._train_neural_fusion_model(features_pca, labels, task_type)
    
    def _train_neural_fusion_model(self, features: np.ndarray, labels: np.ndarray,
                                 task_type: str) -> None:
        """
        Entraîne un modèle de fusion basé sur un réseau de neurones
        
        Args:
            features: Caractéristiques normalisées
            labels: Labels
            task_type: Type de tâche
        """
        class MultimodalFusionNet(nn.Module):
            def __init__(self, input_size: int, hidden_sizes: List[int], output_size: int):
                super(MultimodalFusionNet, self).__init__()
                layers = []
                prev_size = input_size
                
                for hidden_size in hidden_sizes:
                    layers.extend([
                        nn.Linear(prev_size, hidden_size),
                        nn.ReLU(),
                        nn.Dropout(0.2)
                    ])
                    prev_size = hidden_size
                
                layers.append(nn.Linear(prev_size, output_size))
                self.network = nn.Sequential(*layers)
            
            def forward(self, x):
                return self.network(x)
        
        # Déterminer la taille de sortie
        if task_type == "classification":
            output_size = len(set(labels)) if labels is not None else 2
        else:
            output_size = 1
        
        # Créer le modèle
        self.fusion_model = MultimodalFusionNet(
            input_size=features.shape[1],
            hidden_sizes=[128, 64, 32],
            output_size=output_size
        )
        
        # Entraînement
        if labels is not None:
            self._train_neural_network(features, labels, task_type)
    
    def _train_neural_network(self, features: np.ndarray, labels: np.ndarray,
                            task_type: str) -> None:
        """
        Entraîne le réseau de neurones
        
        Args:
            features: Caractéristiques
            labels: Labels
            task_type: Type de tâche
        """
        # Conversion en tenseurs PyTorch
        X = torch.FloatTensor(features)
        y = torch.LongTensor(labels) if task_type == "classification" else torch.FloatTensor(labels)
        
        # Dataset et DataLoader
        dataset = TensorDataset(X, y)
        dataloader = DataLoader(dataset, batch_size=32, shuffle=True)
        
        # Fonction de perte et optimiseur
        if task_type == "classification":
            criterion = nn.CrossEntropyLoss()
        else:
            criterion = nn.MSELoss()
        
        optimizer = optim.Adam(self.fusion_model.parameters(), lr=0.001)
        
        # Entraînement
        self.fusion_model.train()
        for epoch in range(100):
            total_loss = 0
            for batch_X, batch_y in dataloader:
                optimizer.zero_grad()
                outputs = self.fusion_model(batch_X)
                loss = criterion(outputs, batch_y)
                loss.backward()
                optimizer.step()
                total_loss += loss.item()
            
            if epoch % 20 == 0:
                logger.info(f"Époque {epoch}, Perte: {total_loss/len(dataloader):.4f}")
    
    def predict_geological_potential(self, features: np.ndarray) -> Dict[str, Any]:
        """
        Prédit le potentiel géologique à partir des caractéristiques multimodales
        
        Args:
            features: Caractéristiques multimodales
            
        Returns:
            Prédictions et scores de confiance
        """
        if self.fusion_model is None:
            logger.warning("Modèle de fusion non entraîné")
            return {}
        
        # Normalisation et réduction de dimensionnalité
        features_scaled = self.scaler.transform(features)
        features_pca = self.pca.transform(features_scaled)
        
        if self.fusion_method == "ensemble":
            if hasattr(self.fusion_model, 'predict_proba'):
                # Classification
                probabilities = self.fusion_model.predict_proba(features_pca)
                predictions = self.fusion_model.predict(features_pca)
                
                return {
                    'predictions': predictions,
                    'probabilities': probabilities,
                    'confidence': np.max(probabilities, axis=1)
                }
            else:
                # Régression
                predictions = self.fusion_model.predict(features_pca)
                return {
                    'predictions': predictions,
                    'confidence': np.ones_like(predictions) * 0.8  # Confiance par défaut
                }
        
        elif self.fusion_method == "neural":
            self.fusion_model.eval()
            with torch.no_grad():
                X = torch.FloatTensor(features_pca)
                outputs = self.fusion_model(X)
                
                if outputs.shape[1] > 1:  # Classification
                    probabilities = torch.softmax(outputs, dim=1).numpy()
                    predictions = np.argmax(probabilities, axis=1)
                    return {
                        'predictions': predictions,
                        'probabilities': probabilities,
                        'confidence': np.max(probabilities, axis=1)
                    }
                else:  # Régression
                    predictions = outputs.numpy().flatten()
                    return {
                        'predictions': predictions,
                        'confidence': np.ones_like(predictions) * 0.8
                    }
        
        return {}
    
    def detect_anomalies(self, features: np.ndarray, threshold: float = 2.0) -> np.ndarray:
        """
        Détecte les anomalies dans les caractéristiques multimodales
        
        Args:
            features: Caractéristiques multimodales
            threshold: Seuil d'anomalie (écarts-types)
            
        Returns:
            Masque des anomalies
        """
        if features.size == 0:
            return np.array([])
        
        # Normalisation
        features_scaled = self.scaler.transform(features)
        
        # Calcul des scores d'anomalie (distance de Mahalanobis)
        mean = np.mean(features_scaled, axis=0)
        cov = np.cov(features_scaled.T)
        
        try:
            inv_cov = np.linalg.inv(cov)
            diff = features_scaled - mean
            mahalanobis_dist = np.sqrt(np.sum(diff @ inv_cov * diff, axis=1))
            
            # Détection des anomalies
            anomaly_threshold = np.mean(mahalanobis_dist) + threshold * np.std(mahalanobis_dist)
            anomalies = mahalanobis_dist > anomaly_threshold
            
            return anomalies
            
        except np.linalg.LinAlgError:
            # Matrice de covariance singulière, utiliser une méthode alternative
            z_scores = np.abs((features_scaled - mean) / np.std(features_scaled, axis=0))
            anomalies = np.any(z_scores > threshold, axis=1)
            return anomalies
    
    def generate_fusion_report(self, features: np.ndarray, predictions: Dict[str, Any],
                             anomalies: np.ndarray = None) -> Dict[str, Any]:
        """
        Génère un rapport de fusion multimodale
        
        Args:
            features: Caractéristiques multimodales
            predictions: Prédictions du modèle
            anomalies: Masque des anomalies
            
        Returns:
            Rapport de fusion
        """
        report = {
            'summary': {
                'total_features': features.shape[1] if features.size > 0 else 0,
                'total_samples': features.shape[0] if features.size > 0 else 0,
                'anomalies_detected': np.sum(anomalies) if anomalies is not None else 0
            },
            'feature_importance': self.feature_importance,
            'predictions': predictions,
            'recommendations': self._generate_fusion_recommendations(predictions, anomalies)
        }
        
        return report
    
    def _generate_fusion_recommendations(self, predictions: Dict[str, Any],
                                       anomalies: np.ndarray = None) -> List[str]:
        """
        Génère des recommandations basées sur la fusion multimodale
        
        Args:
            predictions: Prédictions du modèle
            anomalies: Masque des anomalies
            
        Returns:
            Liste des recommandations
        """
        recommendations = []
        
        if 'confidence' in predictions:
            avg_confidence = np.mean(predictions['confidence'])
            if avg_confidence > 0.8:
                recommendations.append("Confiance élevée dans les prédictions - Exploration recommandée")
            elif avg_confidence < 0.5:
                recommendations.append("Confiance faible - Collecte de données supplémentaires nécessaire")
        
        if anomalies is not None and np.sum(anomalies) > 0:
            anomaly_rate = np.sum(anomalies) / len(anomalies)
            if anomaly_rate > 0.1:
                recommendations.append("Anomalies détectées - Analyse approfondie requise")
        
        if 'probabilities' in predictions:
            max_probs = np.max(predictions['probabilities'], axis=1)
            high_prob_samples = np.sum(max_probs > 0.8)
            if high_prob_samples > len(max_probs) * 0.3:
                recommendations.append("Nombreux échantillons à haute probabilité - Zone d'intérêt")
        
        return recommendations
    
    def visualize_fusion_results(self, features: np.ndarray, predictions: Dict[str, Any],
                                anomalies: np.ndarray = None) -> plt.Figure:
        """
        Visualise les résultats de la fusion multimodale
        
        Args:
            features: Caractéristiques multimodales
            predictions: Prédictions du modèle
            anomalies: Masque des anomalies
            
        Returns:
            Figure matplotlib
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        if features.size == 0:
            axes[0, 0].text(0.5, 0.5, 'Aucune donnée disponible', 
                           ha='center', va='center', transform=axes[0, 0].transAxes)
            return fig
        
        # Réduction de dimensionnalité pour la visualisation
        pca_viz = PCA(n_components=2)
        features_2d = pca_viz.fit_transform(features)
        
        # Visualisation des prédictions
        if 'predictions' in predictions:
            pred = predictions['predictions']
            scatter = axes[0, 0].scatter(features_2d[:, 0], features_2d[:, 1], 
                                       c=pred, cmap='viridis', alpha=0.7)
            axes[0, 0].set_title('Prédictions du Modèle')
            axes[0, 0].set_xlabel('Composante 1')
            axes[0, 0].set_ylabel('Composante 2')
            plt.colorbar(scatter, ax=axes[0, 0])
        
        # Visualisation des anomalies
        if anomalies is not None:
            colors = ['blue' if not anomaly else 'red' for anomaly in anomalies]
            axes[0, 1].scatter(features_2d[:, 0], features_2d[:, 1], 
                             c=colors, alpha=0.7)
            axes[0, 1].set_title('Détection d\'Anomalies')
            axes[0, 1].set_xlabel('Composante 1')
            axes[0, 1].set_ylabel('Composante 2')
        
        # Distribution des confiances
        if 'confidence' in predictions:
            conf = predictions['confidence']
            axes[1, 0].hist(conf, bins=20, alpha=0.7, edgecolor='black')
            axes[1, 0].set_title('Distribution des Confiances')
            axes[1, 0].set_xlabel('Confiance')
            axes[1, 0].set_ylabel('Fréquence')
        
        # Importance des caractéristiques
        if self.feature_importance:
            importance_values = list(self.feature_importance.values())
            feature_names = [f'F{i}' for i in range(len(importance_values))]
            top_features = sorted(zip(feature_names, importance_values), 
                                key=lambda x: x[1], reverse=True)[:10]
            
            names, values = zip(*top_features)
            axes[1, 1].bar(names, values)
            axes[1, 1].set_title('Top 10 Caractéristiques Importantes')
            axes[1, 1].set_xlabel('Caractéristiques')
            axes[1, 1].set_ylabel('Importance')
            axes[1, 1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        return fig
