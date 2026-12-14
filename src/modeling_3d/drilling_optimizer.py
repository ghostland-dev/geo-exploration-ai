"""
Optimiseur de forage pour l'exploration géologique
Optimise les zones de forage et réduit les coûts exploratoires
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional, Union, Any
import logging
from scipy.optimize import minimize, differential_evolution
from scipy.spatial.distance import cdist
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import plotly.graph_objects as go
from plotly.subplots import make_subplots

logger = logging.getLogger(__name__)

class DrillingOptimizer:
    """
    Optimiseur de forage pour l'exploration géologique et minière
    """
    
    def __init__(self, cost_model: str = "linear"):
        """
        Initialise l'optimiseur de forage
        
        Args:
            cost_model: Modèle de coût ("linear", "exponential", "custom")
        """
        self.cost_model = cost_model
        self.drilling_costs = {}
        self.risk_factors = {}
        self.optimization_results = {}
        
    def set_drilling_costs(self, base_cost: float = 100000.0, 
                          depth_factor: float = 100.0,
                          complexity_factor: float = 1.5) -> None:
        """
        Définit les paramètres de coût de forage
        
        Args:
            base_cost: Coût de base par forage (€)
            depth_factor: Facteur de coût par mètre de profondeur (€/m)
            complexity_factor: Facteur de complexité géologique
        """
        self.drilling_costs = {
            'base_cost': base_cost,
            'depth_factor': depth_factor,
            'complexity_factor': complexity_factor
        }
    
    def calculate_drilling_cost(self, depth: float, complexity: float = 1.0,
                              location: Tuple[float, float, float] = None) -> float:
        """
        Calcule le coût de forage pour une localisation donnée
        
        Args:
            depth: Profondeur de forage (m)
            complexity: Facteur de complexité géologique (1.0 = normal)
            location: Coordonnées de forage (x, y, z)
            
        Returns:
            Coût de forage estimé (€)
        """
        base_cost = self.drilling_costs['base_cost']
        depth_cost = self.drilling_costs['depth_factor'] * depth
        complexity_cost = base_cost * (complexity - 1.0) * self.drilling_costs['complexity_factor']
        
        total_cost = base_cost + depth_cost + complexity_cost
        
        # Ajustement pour la localisation (coût de transport, accessibilité)
        if location is not None:
            x, y, z = location
            # Coût de transport basé sur la distance depuis le centre
            distance = np.sqrt(x**2 + y**2)
            transport_cost = distance * 10.0  # 10€/m de distance
            total_cost += transport_cost
        
        return total_cost
    
    def evaluate_drilling_location(self, location: Tuple[float, float, float],
                                 model_3d: Dict[str, np.ndarray],
                                 grid_coords: np.ndarray) -> Dict[str, float]:
        """
        Évalue une localisation de forage potentielle
        
        Args:
            location: Coordonnées de forage (x, y, z)
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            
        Returns:
            Dictionnaire d'évaluation de la localisation
        """
        x, y, z = location
        
        # Trouver le point le plus proche dans la grille
        distances = np.sqrt(np.sum((grid_coords - np.array([x, y, z]))**2, axis=1))
        closest_idx = np.argmin(distances)
        
        evaluation = {
            'location': location,
            'grid_index': closest_idx,
            'distance_to_grid': distances[closest_idx]
        }
        
        # Évaluer les propriétés géologiques
        if 'geological_units' in model_3d:
            unit = model_3d['geological_units'][closest_idx]
            evaluation['geological_unit'] = unit
            evaluation['geological_score'] = self._score_geological_unit(unit)
        
        # Évaluer les propriétés de réservoir
        if 'reservoir_properties' in model_3d:
            reservoir_props = model_3d['reservoir_properties']
            for prop_name, prop_data in reservoir_props.items():
                evaluation[f'reservoir_{prop_name}'] = prop_data[closest_idx]
        
        # Évaluer le potentiel minéral
        if 'mineral_potential' in model_3d:
            evaluation['mineral_potential'] = model_3d['mineral_potential'][closest_idx]
        
        if 'oil_potential' in model_3d:
            evaluation['oil_potential'] = model_3d['oil_potential'][closest_idx]
        
        # Calculer le score global
        evaluation['total_score'] = self._calculate_total_score(evaluation)
        
        return evaluation
    
    def _score_geological_unit(self, unit: int) -> float:
        """
        Score une unité géologique pour le forage
        
        Args:
            unit: Code de l'unité géologique
            
        Returns:
            Score de l'unité (0-1)
        """
        # Scores basés sur la favorabilité pour l'exploration
        unit_scores = {
            1: 0.3,  # Sédiments fins - faible potentiel
            2: 0.5,  # Sédiments moyens - potentiel modéré
            3: 0.7,  # Sédiments grossiers - bon potentiel
            4: 0.6,  # Roches consolidées - potentiel modéré
            5: 0.8   # Zones de failles - potentiel élevé
        }
        
        return unit_scores.get(unit, 0.5)
    
    def _calculate_total_score(self, evaluation: Dict[str, float]) -> float:
        """
        Calcule le score total d'une localisation de forage
        
        Args:
            evaluation: Évaluation de la localisation
            
        Returns:
            Score total (0-1)
        """
        score = 0.0
        weights = {
            'geological_score': 0.3,
            'mineral_potential': 0.25,
            'oil_potential': 0.25,
            'reservoir_porosity': 0.1,
            'reservoir_permeability': 0.1
        }
        
        for key, weight in weights.items():
            if key in evaluation:
                # Normaliser les valeurs
                value = evaluation[key]
                if key in ['reservoir_porosity', 'reservoir_permeability']:
                    # Normaliser entre 0 et 1
                    value = min(value / 0.4, 1.0)  # Porosité max 40%
                elif key == 'reservoir_permeability':
                    # Normaliser la perméabilité (log scale)
                    value = min(np.log10(value + 1) / 3.0, 1.0)
                
                score += weight * value
        
        return min(score, 1.0)
    
    def optimize_drilling_locations(self, model_3d: Dict[str, np.ndarray],
                                  grid_coords: np.ndarray,
                                  n_wells: int = 5,
                                  budget: float = 1000000.0,
                                  method: str = "genetic") -> Dict[str, Any]:
        """
        Optimise les localisations de forage
        
        Args:
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            n_wells: Nombre de puits à optimiser
            budget: Budget total disponible (€)
            method: Méthode d'optimisation ("genetic", "kmeans", "random")
            
        Returns:
            Résultats de l'optimisation
        """
        if method == "genetic":
            return self._optimize_genetic_algorithm(model_3d, grid_coords, n_wells, budget)
        elif method == "kmeans":
            return self._optimize_kmeans_clustering(model_3d, grid_coords, n_wells, budget)
        elif method == "random":
            return self._optimize_random_sampling(model_3d, grid_coords, n_wells, budget)
        else:
            raise ValueError(f"Méthode d'optimisation non supportée: {method}")
    
    def _optimize_genetic_algorithm(self, model_3d: Dict[str, np.ndarray],
                                  grid_coords: np.ndarray,
                                  n_wells: int, budget: float) -> Dict[str, Any]:
        """
        Optimise les localisations de forage avec un algorithme génétique
        
        Args:
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            n_wells: Nombre de puits
            budget: Budget total
            
        Returns:
            Résultats de l'optimisation
        """
        # Définir les limites de recherche
        x_min, x_max = grid_coords[:, 0].min(), grid_coords[:, 0].max()
        y_min, y_max = grid_coords[:, 1].min(), grid_coords[:, 1].max()
        z_min, z_max = grid_coords[:, 2].min(), grid_coords[:, 2].max()
        
        bounds = [(x_min, x_max), (y_min, y_max), (z_min, z_max)] * n_wells
        
        def objective_function(well_locations):
            """Fonction objectif à minimiser (maximiser le score, minimiser le coût)"""
            locations = well_locations.reshape(n_wells, 3)
            
            total_score = 0.0
            total_cost = 0.0
            
            for i, location in enumerate(locations):
                evaluation = self.evaluate_drilling_location(tuple(location), model_3d, grid_coords)
                total_score += evaluation['total_score']
                
                # Calculer le coût
                depth = -location[2]  # Profondeur positive
                complexity = 1.0 + (1.0 - evaluation['total_score'])  # Plus complexe si score faible
                cost = self.calculate_drilling_cost(depth, complexity, tuple(location))
                total_cost += cost
            
            # Pénalité si le budget est dépassé
            if total_cost > budget:
                penalty = (total_cost - budget) / budget * 10.0
                return -(total_score / n_wells) + penalty
            
            # Maximiser le score par coût
            return -(total_score / n_wells) / (total_cost / budget)
        
        # Optimisation avec algorithme génétique
        result = differential_evolution(
            objective_function,
            bounds,
            maxiter=100,
            popsize=15,
            seed=42
        )
        
        # Extraire les résultats
        optimal_locations = result.x.reshape(n_wells, 3)
        
        # Évaluer chaque localisation optimale
        evaluations = []
        total_cost = 0.0
        total_score = 0.0
        
        for location in optimal_locations:
            evaluation = self.evaluate_drilling_location(tuple(location), model_3d, grid_coords)
            evaluations.append(evaluation)
            
            depth = -location[2]
            complexity = 1.0 + (1.0 - evaluation['total_score'])
            cost = self.calculate_drilling_cost(depth, complexity, tuple(location))
            total_cost += cost
            total_score += evaluation['total_score']
        
        return {
            'method': 'genetic_algorithm',
            'optimal_locations': optimal_locations,
            'evaluations': evaluations,
            'total_cost': total_cost,
            'total_score': total_score,
            'average_score': total_score / n_wells,
            'cost_efficiency': total_score / total_cost,
            'budget_utilization': total_cost / budget,
            'success': result.success
        }
    
    def _optimize_kmeans_clustering(self, model_3d: Dict[str, np.ndarray],
                                  grid_coords: np.ndarray,
                                  n_wells: int, budget: float) -> Dict[str, Any]:
        """
        Optimise les localisations de forage avec clustering K-means
        
        Args:
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            n_wells: Nombre de puits
            budget: Budget total
            
        Returns:
            Résultats de l'optimisation
        """
        # Calculer les scores pour tous les points de la grille
        scores = np.zeros(len(grid_coords))
        
        for i, coord in enumerate(grid_coords):
            evaluation = self.evaluate_drilling_location(tuple(coord), model_3d, grid_coords)
            scores[i] = evaluation['total_score']
        
        # Sélectionner les points avec les meilleurs scores
        top_indices = np.argsort(scores)[-n_wells*3:]  # Prendre 3x plus de candidats
        
        # Clustering K-means sur les meilleurs candidats
        kmeans = KMeans(n_clusters=n_wells, random_state=42, n_init=10)
        cluster_labels = kmeans.fit_predict(grid_coords[top_indices])
        
        # Sélectionner le meilleur point de chaque cluster
        optimal_locations = []
        evaluations = []
        total_cost = 0.0
        total_score = 0.0
        
        for cluster_id in range(n_wells):
            cluster_mask = cluster_labels == cluster_id
            cluster_indices = top_indices[cluster_mask]
            cluster_scores = scores[cluster_indices]
            
            # Prendre le meilleur score du cluster
            best_idx = cluster_indices[np.argmax(cluster_scores)]
            location = grid_coords[best_idx]
            optimal_locations.append(location)
            
            evaluation = self.evaluate_drilling_location(tuple(location), model_3d, grid_coords)
            evaluations.append(evaluation)
            
            depth = -location[2]
            complexity = 1.0 + (1.0 - evaluation['total_score'])
            cost = self.calculate_drilling_cost(depth, complexity, tuple(location))
            total_cost += cost
            total_score += evaluation['total_score']
        
        optimal_locations = np.array(optimal_locations)
        
        return {
            'method': 'kmeans_clustering',
            'optimal_locations': optimal_locations,
            'evaluations': evaluations,
            'total_cost': total_cost,
            'total_score': total_score,
            'average_score': total_score / n_wells,
            'cost_efficiency': total_score / total_cost,
            'budget_utilization': total_cost / budget,
            'success': True
        }
    
    def _optimize_random_sampling(self, model_3d: Dict[str, np.ndarray],
                                grid_coords: np.ndarray,
                                n_wells: int, budget: float) -> Dict[str, Any]:
        """
        Optimise les localisations de forage avec échantillonnage aléatoire
        
        Args:
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            n_wells: Nombre de puits
            budget: Budget total
            
        Returns:
            Résultats de l'optimisation
        """
        # Échantillonnage aléatoire de 1000 candidats
        n_candidates = min(1000, len(grid_coords))
        candidate_indices = np.random.choice(len(grid_coords), n_candidates, replace=False)
        
        # Évaluer tous les candidats
        candidate_scores = []
        candidate_costs = []
        
        for idx in candidate_indices:
            location = grid_coords[idx]
            evaluation = self.evaluate_drilling_location(tuple(location), model_3d, grid_coords)
            
            depth = -location[2]
            complexity = 1.0 + (1.0 - evaluation['total_score'])
            cost = self.calculate_drilling_cost(depth, complexity, tuple(location))
            
            candidate_scores.append(evaluation['total_score'])
            candidate_costs.append(cost)
        
        candidate_scores = np.array(candidate_scores)
        candidate_costs = np.array(candidate_costs)
        
        # Sélectionner les meilleurs candidats qui respectent le budget
        # Utiliser un algorithme glouton
        selected_indices = []
        remaining_budget = budget
        remaining_candidates = list(range(len(candidate_indices)))
        
        while len(selected_indices) < n_wells and remaining_candidates:
            # Trouver le candidat avec le meilleur ratio score/coût
            best_ratio = -1
            best_idx = None
            
            for i, idx in enumerate(remaining_candidates):
                if candidate_costs[idx] <= remaining_budget:
                    ratio = candidate_scores[idx] / candidate_costs[idx]
                    if ratio > best_ratio:
                        best_ratio = ratio
                        best_idx = i
            
            if best_idx is not None:
                selected_idx = remaining_candidates.pop(best_idx)
                selected_indices.append(selected_idx)
                remaining_budget -= candidate_costs[selected_idx]
            else:
                break
        
        # Extraire les localisations optimales
        optimal_locations = grid_coords[candidate_indices[selected_indices]]
        
        # Évaluer les localisations sélectionnées
        evaluations = []
        total_cost = 0.0
        total_score = 0.0
        
        for i, idx in enumerate(selected_indices):
            location = grid_coords[candidate_indices[idx]]
            evaluation = self.evaluate_drilling_location(tuple(location), model_3d, grid_coords)
            evaluations.append(evaluation)
            
            total_cost += candidate_costs[idx]
            total_score += candidate_scores[idx]
        
        return {
            'method': 'random_sampling',
            'optimal_locations': optimal_locations,
            'evaluations': evaluations,
            'total_cost': total_cost,
            'total_score': total_score,
            'average_score': total_score / len(selected_indices) if selected_indices else 0,
            'cost_efficiency': total_score / total_cost if total_cost > 0 else 0,
            'budget_utilization': total_cost / budget,
            'success': len(selected_indices) > 0
        }
    
    def analyze_drilling_risk(self, locations: np.ndarray,
                            model_3d: Dict[str, np.ndarray],
                            grid_coords: np.ndarray) -> Dict[str, Any]:
        """
        Analyse les risques de forage pour les localisations données
        
        Args:
            locations: Localisations de forage
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            
        Returns:
            Analyse des risques
        """
        risk_analysis = {
            'locations': [],
            'risk_scores': [],
            'risk_factors': [],
            'recommendations': []
        }
        
        for location in locations:
            evaluation = self.evaluate_drilling_location(tuple(location), model_3d, grid_coords)
            
            # Calculer le score de risque
            risk_factors = []
            risk_score = 0.0
            
            # Risque géologique
            if 'geological_unit' in evaluation:
                unit = evaluation['geological_unit']
                if unit == 5:  # Zones de failles
                    risk_factors.append("Zone de faille détectée")
                    risk_score += 0.3
            
            # Risque de profondeur
            depth = -location[2]
            if depth > 1000:
                risk_factors.append("Profondeur élevée")
                risk_score += 0.2
            elif depth > 2000:
                risk_factors.append("Très grande profondeur")
                risk_score += 0.4
            
            # Risque de complexité
            if 'total_score' in evaluation:
                score = evaluation['total_score']
                if score < 0.3:
                    risk_factors.append("Complexité géologique élevée")
                    risk_score += 0.3
            
            # Risque de coût
            complexity = 1.0 + (1.0 - evaluation.get('total_score', 0.5))
            cost = self.calculate_drilling_cost(depth, complexity, tuple(location))
            if cost > 500000:  # Coût élevé
                risk_factors.append("Coût de forage élevé")
                risk_score += 0.2
            
            risk_analysis['locations'].append(location)
            risk_analysis['risk_scores'].append(risk_score)
            risk_analysis['risk_factors'].append(risk_factors)
        
        # Recommandations globales
        avg_risk = np.mean(risk_analysis['risk_scores'])
        if avg_risk > 0.7:
            risk_analysis['recommendations'].append("Risque global élevé - Révision des localisations recommandée")
        elif avg_risk > 0.4:
            risk_analysis['recommendations'].append("Risque modéré - Surveillance renforcée recommandée")
        else:
            risk_analysis['recommendations'].append("Risque faible - Forage peut procéder")
        
        return risk_analysis
    
    def visualize_optimization_results(self, optimization_results: Dict[str, Any],
                                     model_3d: Dict[str, np.ndarray],
                                     grid_coords: np.ndarray) -> plt.Figure:
        """
        Visualise les résultats de l'optimisation
        
        Args:
            optimization_results: Résultats de l'optimisation
            model_3d: Modèle géologique 3D
            grid_coords: Coordonnées de la grille 3D
            
        Returns:
            Figure matplotlib
        """
        fig = plt.figure(figsize=(20, 15))
        
        # Sous-graphiques
        gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
        
        # 1. Carte des localisations optimales (vue de dessus)
        ax1 = fig.add_subplot(gs[0, 0])
        if 'geological_units' in model_3d:
            # Afficher les unités géologiques en arrière-plan
            units_2d = model_3d['geological_units'].reshape(self.grid_resolution)
            slice_2d = units_2d[:, :, self.grid_resolution[2]//2]
            ax1.imshow(slice_2d.T, aspect='auto', origin='lower', alpha=0.7, cmap='tab10')
        
        # Localisations optimales
        locations = optimization_results['optimal_locations']
        ax1.scatter(locations[:, 0], locations[:, 1], c='red', s=100, marker='x', linewidth=3)
        ax1.set_title('Localisations Optimales de Forage')
        ax1.set_xlabel('X (m)')
        ax1.set_ylabel('Y (m)')
        
        # 2. Profils de profondeur
        ax2 = fig.add_subplot(gs[0, 1])
        depths = -locations[:, 2]
        ax2.bar(range(len(depths)), depths, color='skyblue', alpha=0.7)
        ax2.set_title('Profondeurs de Forage')
        ax2.set_xlabel('Puits')
        ax2.set_ylabel('Profondeur (m)')
        ax2.grid(True, alpha=0.3)
        
        # 3. Scores d'évaluation
        ax3 = fig.add_subplot(gs[0, 2])
        scores = [eval['total_score'] for eval in optimization_results['evaluations']]
        ax3.bar(range(len(scores)), scores, color='green', alpha=0.7)
        ax3.set_title('Scores d\'Évaluation')
        ax3.set_xlabel('Puits')
        ax3.set_ylabel('Score (0-1)')
        ax3.grid(True, alpha=0.3)
        
        # 4. Analyse des coûts
        ax4 = fig.add_subplot(gs[1, 0])
        costs = []
        for i, location in enumerate(locations):
            depth = -location[2]
            complexity = 1.0 + (1.0 - scores[i])
            cost = self.calculate_drilling_cost(depth, complexity, tuple(location))
            costs.append(cost)
        
        ax4.bar(range(len(costs)), costs, color='orange', alpha=0.7)
        ax4.set_title('Coûts de Forage')
        ax4.set_xlabel('Puits')
        ax4.set_ylabel('Coût (€)')
        ax4.grid(True, alpha=0.3)
        
        # 5. Efficacité coût/score
        ax5 = fig.add_subplot(gs[1, 1])
        efficiency = [score/cost*1000000 for score, cost in zip(scores, costs)]
        ax5.bar(range(len(efficiency)), efficiency, color='purple', alpha=0.7)
        ax5.set_title('Efficacité Coût/Score')
        ax5.set_xlabel('Puits')
        ax5.set_ylabel('Score/Coût (×10⁶)')
        ax5.grid(True, alpha=0.3)
        
        # 6. Distribution des propriétés de réservoir
        ax6 = fig.add_subplot(gs[1, 2])
        if 'reservoir_properties' in model_3d:
            porosity = model_3d['reservoir_properties']['porosity']
            porosity_at_locations = []
            for location in locations:
                distances = np.sqrt(np.sum((grid_coords - location)**2, axis=1))
                closest_idx = np.argmin(distances)
                porosity_at_locations.append(porosity[closest_idx])
            
            ax6.hist(porosity_at_locations, bins=10, color='brown', alpha=0.7, edgecolor='black')
            ax6.set_title('Porosité aux Localisations')
            ax6.set_xlabel('Porosité')
            ax6.set_ylabel('Fréquence')
            ax6.grid(True, alpha=0.3)
        
        # 7. Vue 3D des localisations
        ax7 = fig.add_subplot(gs[2, :], projection='3d')
        
        # Afficher un échantillon du modèle 3D
        if 'geological_units' in model_3d:
            units_3d = model_3d['geological_units'].reshape(self.grid_resolution)
            # Prendre un échantillon pour la visualisation
            step = max(1, self.grid_resolution[0] // 20)
            x_sample = grid_coords[::step, 0].reshape(self.grid_resolution)[::step, ::step, ::step]
            y_sample = grid_coords[::step, 1].reshape(self.grid_resolution)[::step, ::step, ::step]
            z_sample = grid_coords[::step, 2].reshape(self.grid_resolution)[::step, ::step, ::step]
            units_sample = units_3d[::step, ::step, ::step]
            
            # Scatter plot des unités géologiques
            scatter = ax7.scatter(x_sample.flatten(), y_sample.flatten(), z_sample.flatten(),
                                c=units_sample.flatten(), cmap='tab10', alpha=0.3, s=1)
        
        # Localisations optimales
        ax7.scatter(locations[:, 0], locations[:, 1], locations[:, 2],
                   c='red', s=200, marker='^', label='Puits optimaux')
        
        ax7.set_title('Vue 3D des Localisations Optimales')
        ax7.set_xlabel('X (m)')
        ax7.set_ylabel('Y (m)')
        ax7.set_zlabel('Z (m)')
        ax7.legend()
        
        # Statistiques textuelles
        stats_text = f"""
        Méthode: {optimization_results['method']}
        Nombre de puits: {len(locations)}
        Coût total: {optimization_results['total_cost']:,.0f} €
        Score moyen: {optimization_results['average_score']:.3f}
        Efficacité: {optimization_results['cost_efficiency']:.6f}
        Utilisation budget: {optimization_results['budget_utilization']:.1%}
        """
        
        fig.text(0.02, 0.02, stats_text, fontsize=10, verticalalignment='bottom',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        return fig
    
    def generate_optimization_report(self, optimization_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Génère un rapport d'optimisation des forages
        
        Args:
            optimization_results: Résultats de l'optimisation
            
        Returns:
            Rapport d'optimisation
        """
        report = {
            'summary': {
                'method': optimization_results['method'],
                'n_wells': len(optimization_results['optimal_locations']),
                'total_cost': optimization_results['total_cost'],
                'total_score': optimization_results['total_score'],
                'average_score': optimization_results['average_score'],
                'cost_efficiency': optimization_results['cost_efficiency'],
                'budget_utilization': optimization_results['budget_utilization'],
                'success': optimization_results['success']
            },
            'well_details': [],
            'recommendations': []
        }
        
        # Détails de chaque puits
        for i, (location, evaluation) in enumerate(zip(
            optimization_results['optimal_locations'],
            optimization_results['evaluations']
        )):
            well_detail = {
                'well_id': i + 1,
                'location': {
                    'x': float(location[0]),
                    'y': float(location[1]),
                    'z': float(location[2]),
                    'depth': float(-location[2])
                },
                'evaluation': evaluation,
                'cost': self.calculate_drilling_cost(
                    -location[2],
                    1.0 + (1.0 - evaluation['total_score']),
                    tuple(location)
                )
            }
            report['well_details'].append(well_detail)
        
        # Recommandations
        if optimization_results['budget_utilization'] > 0.9:
            report['recommendations'].append("Budget presque entièrement utilisé - Optimisation efficace")
        
        if optimization_results['average_score'] > 0.7:
            report['recommendations'].append("Scores élevés - Localisations de haute qualité")
        elif optimization_results['average_score'] < 0.4:
            report['recommendations'].append("Scores faibles - Considérer des localisations alternatives")
        
        if optimization_results['cost_efficiency'] > 0.001:
            report['recommendations'].append("Efficacité coût élevée - Bon rapport qualité/prix")
        
        if not optimization_results['success']:
            report['recommendations'].append("Optimisation non convergée - Réessayer avec d'autres paramètres")
        
        return report
