#!/usr/bin/env python3
"""
Démonstration des améliorations de l'interface utilisateur
Montre les nouveaux composants et icônes
"""

import sys
import os
from pathlib import Path

# Ajouter le chemin du projet
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

import streamlit as st
from src.utils import Icons, UIComponents, apply_custom_styles

def main():
    """Démonstration des améliorations UI"""
    
    # Configuration de la page
    st.set_page_config(
        page_title="Démonstration UI - Exploration Géologique",
        page_icon=":material/landscape:",
        layout="wide"
    )
    
    # Appliquer les styles personnalisés
    apply_custom_styles()
    
    # En-tête principal
    UIComponents.page_header(
        "Démonstration des Améliorations UI",
        "Nouveaux composants et icônes pour une meilleure expérience utilisateur",
        "target"
    )
    
    # Section des icônes
    st.markdown("## Nouveaux Composants d'Interface")
    
    col1, col2 = st.columns(2)
    
    with col1:
        UIComponents.info_card(
            "Icônes Modernes",
            "Remplacement des emojis par des icônes cohérentes et professionnelles",
            "chart",
            "blue"
        )
        
        # Exemples d'icônes
        st.markdown("### Exemples d'icônes disponibles :")
        icon_examples = [
            ("home", "Accueil"),
            ("analysis", "Analyse"),
            ("modeling", "Modélisation"),
            ("drilling", "Forage"),
            ("reports", "Rapports"),
            ("success", "Succès"),
            ("error", "Erreur"),
            ("warning", "Avertissement"),
            ("info", "Information")
        ]
        
        for icon_name, description in icon_examples:
            st.write(f"{Icons.display_icon(icon_name, description, 20)}")
    
    with col2:
        UIComponents.info_card(
            "Composants UI",
            "Nouveaux composants pour une interface plus moderne et intuitive",
            "cube",
            "green"
        )
        
        # Exemples de composants
        st.markdown("### Exemples de composants :")
        
        # Boutons
        if UIComponents.create_button("Bouton Principal", "success", "btn1", "primary"):
            UIComponents.success_message("Bouton cliqué avec succès !")
        
        if UIComponents.create_button("Bouton Secondaire", "warning", "btn2", "secondary"):
            UIComponents.warning_message("Bouton secondaire cliqué !")
        
        # Slider
        value = UIComponents.create_slider(
            "Paramètre de sensibilité", 
            0.0, 1.0, 0.5, 
            "slider",
            "Ajustez la sensibilité de l'analyse"
        )
        st.write(f"Valeur sélectionnée : {value}")
    
    # Section des métriques
    st.markdown("## Cartes de Métriques Améliorées")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        UIComponents.metric_card(
            "Précision",
            "95.2%",
            "+2.1% vs hier",
            "optimization"
        )
    
    with col2:
        UIComponents.metric_card(
            "Analyses",
            "1,247",
            "+156 cette semaine",
            "chart"
        )
    
    with col3:
        UIComponents.metric_card(
            "Temps moyen",
            "2.3s",
            "-0.5s vs avant",
            "clock"
        )
    
    with col4:
        UIComponents.metric_card(
            "Satisfaction",
            "4.8/5",
            "+0.3 vs mois dernier",
            "star"
        )
    
    # Section des barres de progression
    st.markdown("## Barres de Progression Améliorées")
    
    UIComponents.progress_bar_with_text(75, "Traitement des données sismiques", "blue")
    UIComponents.progress_bar_with_text(45, "Analyse géophysique", "green")
    UIComponents.progress_bar_with_text(90, "Modélisation 3D", "orange")
    UIComponents.progress_bar_with_text(60, "Optimisation des forages", "purple")
    
    # Section des messages de statut
    st.markdown("## Messages de Statut Améliorés")
    
    col1, col2 = st.columns(2)
    
    with col1:
        UIComponents.success_message("Analyse terminée avec succès !")
        UIComponents.warning_message("Attention : Données manquantes détectées")
        UIComponents.info_message("Nouvelle version disponible")
    
    with col2:
        UIComponents.error_message("Erreur lors du traitement")
        UIComponents.loading_spinner("Chargement des données...")
    
    # Section des onglets
    st.markdown("## Onglets avec Icônes")
    
    tab_names = ["Données", "Analyse", "Résultats", "Rapports"]
    tab_icons = ["data", "analysis", "results", "reports"]
    
    tabs = UIComponents.create_tabs(tab_names, tab_icons)
    
    with tabs[0]:
        UIComponents.info_card(
            "Données",
            "Gestion et visualisation des données d'exploration",
            "data",
            "blue"
        )
    
    with tabs[1]:
        UIComponents.info_card(
            "Analyse",
            "Traitement et analyse des données géologiques",
            "analysis",
            "green"
        )
    
    with tabs[2]:
        UIComponents.info_card(
            "Résultats",
            "Visualisation des résultats d'analyse",
            "results",
            "orange"
        )
    
    with tabs[3]:
        UIComponents.info_card(
            "Rapports",
            "Génération de rapports détaillés",
            "reports",
            "purple"
        )
    
    # Section des zones de téléchargement
    st.markdown("## Zones de Téléchargement Améliorées")
    
    UIComponents.data_upload_area(
        "Télécharger des données sismiques",
        [".sgy", ".segy", ".dat"],
        "upload"
    )
    
    UIComponents.data_upload_area(
        "Télécharger des images satellites",
        [".tif", ".tiff", ".jpg", ".png"],
        "image"
    )
    
    # Footer
    st.markdown("---")
    st.markdown(f"""
    <div style="text-align: center; color: #666; padding: 2rem;">
        {Icons.display_icon("info", "Démonstration des améliorations UI", 16)}<br>
        Système d'Exploration Géologique et Minière Avancée
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
