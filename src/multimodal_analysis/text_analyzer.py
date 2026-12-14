"""
Analyseur de texte pour l'exploration géologique
Traite les descriptions textuelles et rapports géologiques pour extraire des informations
"""

import re
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional, Union
from pathlib import Path
import logging
from transformers import pipeline, AutoTokenizer, AutoModel
import torch
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
import spacy
from collections import Counter
import matplotlib.pyplot as plt

logger = logging.getLogger(__name__)

class TextAnalyzer:
    """
    Analyseur de texte pour l'exploration géologique et minière
    """
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialise l'analyseur de texte
        
        Args:
            model_name: Nom du modèle de transformation de phrases
        """
        self.model_name = model_name
        self.sentence_model = SentenceTransformer(model_name)
        self.nlp = None
        self.geological_terms = self._load_geological_terms()
        self.mineral_terms = self._load_mineral_terms()
        
        # Initialiser spaCy si disponible
        try:
            self.nlp = spacy.load("fr_core_news_sm")
        except OSError:
            try:
                self.nlp = spacy.load("en_core_web_sm")
                logger.warning("Modèle français non trouvé, utilisation du modèle anglais")
            except OSError:
                logger.warning("spaCy non disponible, analyse NER limitée")
    
    def _load_geological_terms(self) -> List[str]:
        """
        Charge la liste des termes géologiques
        
        Returns:
            Liste des termes géologiques
        """
        return [
            "faille", "fracture", "plissement", "anticlinal", "synclinal",
            "intrusion", "dike", "sill", "batholite", "laccolite",
            "stratum", "couche", "horizon", "formation", "groupe",
            "sédimentaire", "métamorphique", "igné", "volcanique",
            "altération", "hydrothermale", "métasomatisme", "recristallisation",
            "porosité", "perméabilité", "réservoir", "piège", "trappe",
            "gisement", "minéralisation", "veine", "filon", "stockwork",
            "oxydation", "sulfuration", "carbonatation", "silicification",
            "argilisation", "séricitisation", "chloritisation", "épidotisation"
        ]
    
    def _load_mineral_terms(self) -> List[str]:
        """
        Charge la liste des termes minéraux
        
        Returns:
            Liste des termes minéraux
        """
        return [
            "quartz", "feldspath", "mica", "biotite", "muscovite",
            "pyroxène", "amphibole", "olivine", "plagioclase", "orthose",
            "calcite", "dolomite", "aragonite", "sidérite", "magnésite",
            "pyrite", "chalcopyrite", "sphalérite", "galène", "blende",
            "hématite", "magnétite", "limonite", "goethite", "sidérite",
            "cuivre", "or", "argent", "plomb", "zinc", "fer", "nickel",
            "uranium", "thorium", "lithium", "cobalt", "molybdène",
            "tungstène", "étain", "antimoine", "bismuth", "mercure"
        ]
    
    def load_text_data(self, file_path: Union[str, Path]) -> str:
        """
        Charge les données textuelles depuis un fichier
        
        Args:
            file_path: Chemin vers le fichier texte
            
        Returns:
            Contenu textuel
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            logger.info(f"Données textuelles chargées: {len(content)} caractères")
            return content
        except Exception as e:
            logger.error(f"Erreur lors du chargement du fichier texte: {e}")
            raise
    
    def preprocess_text(self, text: str) -> str:
        """
        Prétraitement du texte
        
        Args:
            text: Texte brut
            
        Returns:
            Texte prétraité
        """
        # Normalisation des espaces
        text = re.sub(r'\s+', ' ', text)
        
        # Suppression des caractères spéciaux non géologiques
        text = re.sub(r'[^\w\s\-\.\,\;\:\!\?\(\)\[\]\/]', ' ', text)
        
        # Conversion en minuscules
        text = text.lower()
        
        # Suppression des mots vides géologiques
        stop_words = ['le', 'la', 'les', 'de', 'du', 'des', 'un', 'une', 'et', 'ou', 'mais', 'donc', 'car']
        words = text.split()
        words = [word for word in words if word not in stop_words]
        
        return ' '.join(words)
    
    def extract_geological_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extrait les entités géologiques du texte
        
        Args:
            text: Texte à analyser
            
        Returns:
            Dictionnaire des entités extraites
        """
        entities = {
            'geological_terms': [],
            'mineral_terms': [],
            'locations': [],
            'measurements': [],
            'formations': [],
            'structures': []
        }
        
        # Extraction des termes géologiques
        for term in self.geological_terms:
            if term in text.lower():
                entities['geological_terms'].append(term)
        
        # Extraction des termes minéraux
        for mineral in self.mineral_terms:
            if mineral in text.lower():
                entities['mineral_terms'].append(mineral)
        
        # Extraction des mesures (profondeur, épaisseur, etc.)
        measurement_patterns = [
            r'(\d+(?:\.\d+)?)\s*m(?:ètres?)?',
            r'(\d+(?:\.\d+)?)\s*km',
            r'(\d+(?:\.\d+)?)\s*cm',
            r'(\d+(?:\.\d+)?)\s*mm',
            r'(\d+(?:\.\d+)?)\s*%',
            r'(\d+(?:\.\d+)?)\s*g/t',
            r'(\d+(?:\.\d+)?)\s*ppm'
        ]
        
        for pattern in measurement_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            entities['measurements'].extend(matches)
        
        # Extraction des formations géologiques
        formation_patterns = [
            r'formation\s+([A-Za-z\s]+)',
            r'groupe\s+([A-Za-z\s]+)',
            r'horizon\s+([A-Za-z\s]+)',
            r'couche\s+([A-Za-z\s]+)'
        ]
        
        for pattern in formation_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            entities['formations'].extend([match.strip() for match in matches])
        
        # Extraction des structures géologiques
        structure_patterns = [
            r'faille\s+([A-Za-z\s]+)',
            r'anticlinal\s+([A-Za-z\s]+)',
            r'synclinal\s+([A-Za-z\s]+)',
            r'intrusion\s+([A-Za-z\s]+)'
        ]
        
        for pattern in structure_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            entities['structures'].extend([match.strip() for match in matches])
        
        # Utilisation de spaCy pour l'analyse NER si disponible
        if self.nlp:
            doc = self.nlp(text)
            for ent in doc.ents:
                if ent.label_ in ['LOC', 'GPE']:  # Localisation
                    entities['locations'].append(ent.text)
        
        return entities
    
    def compute_text_embeddings(self, text: str) -> np.ndarray:
        """
        Calcule les embeddings du texte
        
        Args:
            text: Texte à encoder
            
        Returns:
            Embeddings du texte
        """
        # Diviser le texte en phrases
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Calculer les embeddings
        embeddings = self.sentence_model.encode(sentences)
        
        return embeddings
    
    def extract_geological_concepts(self, text: str) -> Dict[str, float]:
        """
        Extrait les concepts géologiques et leurs scores de confiance
        
        Args:
            text: Texte à analyser
            
        Returns:
            Dictionnaire des concepts et leurs scores
        """
        concepts = {}
        
        # Concepts géologiques principaux
        geological_concepts = {
            'tectonique': ['faille', 'fracture', 'plissement', 'déformation'],
            'sédimentaire': ['sédiment', 'dépôt', 'stratum', 'couche'],
            'métamorphique': ['métamorphisme', 'recristallisation', 'schiste', 'gneiss'],
            'igné': ['magma', 'lave', 'intrusion', 'volcan'],
            'minéralisation': ['minéral', 'ore', 'veine', 'filon', 'gisement'],
            'altération': ['altération', 'hydrothermale', 'oxydation', 'sulfuration'],
            'réservoir': ['porosité', 'perméabilité', 'réservoir', 'piège'],
            'exploration': ['forage', 'échantillon', 'prospection', 'exploration']
        }
        
        text_lower = text.lower()
        
        for concept, keywords in geological_concepts.items():
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    score += 1
            concepts[concept] = score / len(keywords)
        
        return concepts
    
    def classify_geological_document(self, text: str) -> Dict[str, float]:
        """
        Classifie le type de document géologique
        
        Args:
            text: Texte à classifier
            
        Returns:
            Scores de classification
        """
        document_types = {
            'rapport_exploration': ['forage', 'échantillon', 'prospection', 'exploration', 'gisement'],
            'etude_geologique': ['formation', 'stratum', 'couche', 'horizon', 'groupe'],
            'analyse_minerale': ['minéral', 'cristal', 'composition', 'analyse', 'spectre'],
            'cartographie': ['carte', 'topographie', 'relief', 'altitude', 'coordonnées'],
            'etude_tectonique': ['faille', 'fracture', 'déformation', 'tectonique', 'structure']
        }
        
        text_lower = text.lower()
        scores = {}
        
        for doc_type, keywords in document_types.items():
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    score += 1
            scores[doc_type] = score / len(keywords)
        
        return scores
    
    def extract_measurements(self, text: str) -> Dict[str, List[float]]:
        """
        Extrait les mesures géologiques du texte
        
        Args:
            text: Texte à analyser
            
        Returns:
            Dictionnaire des mesures par type
        """
        measurements = {
            'profondeurs': [],
            'epaisseurs': [],
            'concentrations': [],
            'pourcentages': [],
            'coordonnees': []
        }
        
        # Profondeurs
        depth_patterns = [
            r'(\d+(?:\.\d+)?)\s*m(?:ètres?)?\s*(?:de\s*)?profondeur',
            r'profondeur\s*(?:de\s*)?(\d+(?:\.\d+)?)\s*m(?:ètres?)?',
            r'à\s*(\d+(?:\.\d+)?)\s*m(?:ètres?)?'
        ]
        
        for pattern in depth_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            measurements['profondeurs'].extend([float(match) for match in matches])
        
        # Épaisseurs
        thickness_patterns = [
            r'(\d+(?:\.\d+)?)\s*m(?:ètres?)?\s*(?:d\s*)?épaisseur',
            r'épaisseur\s*(?:de\s*)?(\d+(?:\.\d+)?)\s*m(?:ètres?)?',
            r'puissance\s*(?:de\s*)?(\d+(?:\.\d+)?)\s*m(?:ètres?)?'
        ]
        
        for pattern in thickness_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            measurements['epaisseurs'].extend([float(match) for match in matches])
        
        # Concentrations
        concentration_patterns = [
            r'(\d+(?:\.\d+)?)\s*g/t',
            r'(\d+(?:\.\d+)?)\s*ppm',
            r'(\d+(?:\.\d+)?)\s*ppb'
        ]
        
        for pattern in concentration_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            measurements['concentrations'].extend([float(match) for match in matches])
        
        # Pourcentages
        percentage_patterns = [
            r'(\d+(?:\.\d+)?)\s*%',
            r'(\d+(?:\.\d+)?)\s*pour\s*cent'
        ]
        
        for pattern in percentage_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            measurements['pourcentages'].extend([float(match) for match in matches])
        
        # Coordonnées
        coord_patterns = [
            r'(\d+(?:\.\d+)?)°\s*(\d+(?:\.\d+)?)\s*[NS]\s*(\d+(?:\.\d+)?)°\s*(\d+(?:\.\d+)?)\s*[EW]',
            r'(\d+(?:\.\d+)?),\s*(\d+(?:\.\d+)?)'
        ]
        
        for pattern in coord_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match) == 4:  # Coordonnées complètes
                    measurements['coordonnees'].append([float(x) for x in match])
                elif len(match) == 2:  # Coordonnées simples
                    measurements['coordonnees'].append([float(x) for x in match])
        
        return measurements
    
    def cluster_text_documents(self, texts: List[str], n_clusters: int = 5) -> Dict[str, any]:
        """
        Clustering des documents textuels
        
        Args:
            texts: Liste des textes à clusteriser
            n_clusters: Nombre de clusters
            
        Returns:
            Résultats du clustering
        """
        # Calculer les embeddings
        embeddings = self.sentence_model.encode(texts)
        
        # Clustering K-means
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        cluster_labels = kmeans.fit_predict(embeddings)
        
        # Analyser les clusters
        cluster_analysis = {}
        for i in range(n_clusters):
            cluster_texts = [texts[j] for j in range(len(texts)) if cluster_labels[j] == i]
            cluster_embeddings = embeddings[cluster_labels == i]
            
            # Concepts dominants dans le cluster
            all_text = ' '.join(cluster_texts)
            concepts = self.extract_geological_concepts(all_text)
            
            cluster_analysis[f'cluster_{i}'] = {
                'size': len(cluster_texts),
                'concepts': concepts,
                'texts': cluster_texts
            }
        
        return {
            'labels': cluster_labels,
            'clusters': cluster_analysis,
            'centers': kmeans.cluster_centers_
        }
    
    def generate_text_report(self, text: str) -> Dict[str, any]:
        """
        Génère un rapport d'analyse textuelle
        
        Args:
            text: Texte analysé
            
        Returns:
            Rapport d'analyse textuelle
        """
        # Extraction des entités
        entities = self.extract_geological_entities(text)
        
        # Extraction des concepts
        concepts = self.extract_geological_concepts(text)
        
        # Classification du document
        doc_classification = self.classify_geological_document(text)
        
        # Extraction des mesures
        measurements = self.extract_measurements(text)
        
        # Calcul des embeddings
        embeddings = self.compute_text_embeddings(text)
        
        report = {
            'summary': {
                'text_length': len(text),
                'word_count': len(text.split()),
                'sentence_count': len(re.split(r'[.!?]+', text)),
                'geological_terms': len(entities['geological_terms']),
                'mineral_terms': len(entities['mineral_terms']),
                'measurements': sum(len(v) for v in measurements.values())
            },
            'entities': entities,
            'concepts': concepts,
            'document_type': doc_classification,
            'measurements': measurements,
            'confidence_scores': {
                'entity_extraction': min(0.95, len(entities['geological_terms']) / 10),
                'concept_analysis': max(concepts.values()) if concepts else 0,
                'document_classification': max(doc_classification.values()) if doc_classification else 0
            },
            'recommendations': self._generate_text_recommendations(entities, concepts)
        }
        
        return report
    
    def _generate_text_recommendations(self, entities: Dict[str, List[str]], 
                                     concepts: Dict[str, float]) -> List[str]:
        """
        Génère des recommandations basées sur l'analyse textuelle
        
        Args:
            entities: Entités extraites
            concepts: Concepts géologiques
            
        Returns:
            Liste des recommandations
        """
        recommendations = []
        
        if len(entities['mineral_terms']) > 5:
            recommendations.append("Termes minéraux nombreux - Potentiel minéral élevé")
        
        if concepts.get('minéralisation', 0) > 0.5:
            recommendations.append("Concepts de minéralisation détectés - Zone d'intérêt")
        
        if len(entities['measurements']) > 10:
            recommendations.append("Données quantitatives importantes - Analyse détaillée possible")
        
        if concepts.get('exploration', 0) > 0.3:
            recommendations.append("Concepts d'exploration présents - Données d'exploration")
        
        if concepts.get('tectonique', 0) > 0.4:
            recommendations.append("Structure tectonique complexe - Analyse structurale nécessaire")
        
        return recommendations
    
    def visualize_text_analysis(self, concepts: Dict[str, float], 
                              entities: Dict[str, List[str]]) -> plt.Figure:
        """
        Visualise l'analyse textuelle
        
        Args:
            concepts: Concepts géologiques
            entities: Entités extraites
            
        Returns:
            Figure matplotlib
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Concepts géologiques
        if concepts:
            concept_names = list(concepts.keys())
            concept_scores = list(concepts.values())
            axes[0, 0].bar(concept_names, concept_scores)
            axes[0, 0].set_title('Concepts Géologiques')
            axes[0, 0].set_ylabel('Score')
            axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Entités géologiques
        entity_counts = {k: len(v) for k, v in entities.items() if v}
        if entity_counts:
            axes[0, 1].bar(entity_counts.keys(), entity_counts.values())
            axes[0, 1].set_title('Entités Extraites')
            axes[0, 1].set_ylabel('Nombre')
            axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Distribution des termes minéraux
        if entities['mineral_terms']:
            mineral_counts = Counter(entities['mineral_terms'])
            minerals = list(mineral_counts.keys())[:10]  # Top 10
            counts = list(mineral_counts.values())[:10]
            axes[1, 0].bar(minerals, counts)
            axes[1, 0].set_title('Termes Minéraux (Top 10)')
            axes[1, 0].set_ylabel('Fréquence')
            axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Distribution des termes géologiques
        if entities['geological_terms']:
            geo_counts = Counter(entities['geological_terms'])
            geo_terms = list(geo_counts.keys())[:10]  # Top 10
            counts = list(geo_counts.values())[:10]
            axes[1, 1].bar(geo_terms, counts)
            axes[1, 1].set_title('Termes Géologiques (Top 10)')
            axes[1, 1].set_ylabel('Fréquence')
            axes[1, 1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        return fig
