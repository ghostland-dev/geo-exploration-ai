"""
Application Streamlit pour l'exploration géologique et minière
Interface utilisateur principale pour l'analyse multimodale et la modélisation 3D
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from pathlib import Path
import sys
import os

# Ajouter le chemin du projet
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

# The analysis engines live in src/multimodal_analysis and src/modeling_3d.
# This UI demonstrates them on synthetic data, so it does not import them
# (that keeps the demo free of the heavy torch / obspy / rasterio stack).
from src.utils import Icons, UIComponents, create_sidebar_icon, create_status_icon, apply_custom_styles
from src.utils import mission

# Configuration de la page
st.set_page_config(
    page_title="AI Geological Exploration",
    page_icon=":material/landscape:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #c3e6cb;
    }
    .warning-message {
        background-color: #fff3cd;
        color: #856404;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #ffeaa7;
    }
</style>
""", unsafe_allow_html=True)

def create_streamlit_app():
    """Crée l'application Streamlit principale"""
    
    # Appliquer les styles personnalisés
    apply_custom_styles()
    st.markdown(mission.MISSION_CSS, unsafe_allow_html=True)
    
    # En-tête principal avec composant moderne
    UIComponents.page_header(
        "Advanced Geological & Mining Exploration",
        "Multimodal analysis and predictive 3D subsurface modeling",
        "drill"
    )
    
    # Sidebar pour la navigation
    st.sidebar.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    ">
        <h2 style="color: white; margin: 0;">
            {Icons.display_icon("navigation", "Navigation", 24)}
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Options de navigation avec icônes
    navigation_options = [
        ("Home", "home"),
        ("Multimodal Analysis", "analysis"),
        ("3D Modeling", "modeling"),
        ("Drilling Optimization", "drilling"),
        ("Reports", "reports")
    ]
    
    page_names = [name for name, icon in navigation_options]
    
    page = st.sidebar.selectbox(
        "Choose a section",
        page_names,
        key="page",
    )
    mission_box = st.sidebar.container()
    
    if page == "Home":
        show_home_page()
    elif page == "Multimodal Analysis":
        show_multimodal_analysis_page()
    elif page == "3D Modeling":
        show_3d_modeling_page()
    elif page == "Drilling Optimization":
        show_drilling_optimization_page()
    elif page == "Reports":
        show_reports_page()

    # Drawn last so that a step finished during this run is already ticked.
    mission.sidebar(mission_box)

def show_home_page():
    """Affiche la page d'accueil"""

    q1, q2 = st.columns([3, 1])
    with q1:
        st.markdown(f"""<div class="quest"><h4>{Icons.display_icon("compass", "Your mission: find where to drill on the Northern Ridge prospect", 18)}</h4>
        Work through the 8 steps in the sidebar: read the seismic survey, process geophysics and satellite data,
        mine the field report, fuse everything, build the 3D model, plan the wells and present the report.
        Every step earns XP and moves you up from <b>Intern</b> to <b>Chief geologist</b>. All data is synthetic, so just click.</div>""",
                    unsafe_allow_html=True)
    with q2:
        st.write("")
        st.button(":material/rocket_launch: Start the mission", type="primary", use_container_width=True,
                  on_click=mission.go_to, args=("Multimodal Analysis",))
    
    # Vue d'ensemble avec composant moderne
    UIComponents.info_card(
        "System overview",
        "An AI system for geological and mining exploration: multimodal data analysis and predictive 3D modeling of the subsurface.",
        "target",
        "blue"
    )
    
    # Métriques principales avec composants modernes
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        UIComponents.metric_card(
            "Multimodal Analyses",
            "4",
            "Seismic, geophysics, satellite, text",
            "chart"
        )
    
    with col2:
        UIComponents.metric_card(
            "3D Modeling",
            "Predictive",
            "Subsurface reconstruction",
            "cube"
        )
    
    with col3:
        UIComponents.metric_card(
            "Drilling Optimization",
            "AI",
            "Lower costs",
            "drill"
        )
    
    with col4:
        UIComponents.metric_card(
            "Accuracy",
            "95%",
            "+5% vs classic methods",
            "optimization"
        )
    
    # Description des fonctionnalités avec composants modernes
    st.markdown("## :material/rocket_launch: Main features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        UIComponents.info_card(
            "Multimodal Analysis",
            """
            • Seismic data: 2D/3D processing and attribute extraction
            • Geophysical data: magnetic, gravity, electromagnetic
            • Satellite images: geological mapping and mineral detection
            • Text descriptions: geological information extraction
            """,
            "analysis",
            "green"
        )
    
    with col2:
        UIComponents.info_card(
            "Predictive 3D Modeling",
            """
            • 3D reconstruction: combining many data sources
            • Deposit prediction: minerals and oil
            • Physical properties: density, velocity, resistivity
            • Structural features: faults, fractures
            """,
            "modeling",
            "purple"
        )
    
    UIComponents.info_card(
        "Drilling Optimization",
        """
        • Optimal placement: genetic algorithms and clustering
        • Lower costs: detailed cost models
        • Risk analysis: multi-criteria assessment
        • Detailed reports: tailored recommendations
        """,
        "drilling",
        "orange"
    )
    
    # Diagramme de flux
    st.markdown("## :material/account_tree: Workflow")
    
    # Créer un diagramme de flux avec Plotly
    fig = go.Figure()
    
    # Positions des nœuds
    nodes = [
        {"x": 0, "y": 0, "label": "Multimodal\nData"},
        {"x": 1, "y": 0, "label": "AI\nAnalysis"},
        {"x": 2, "y": 0, "label": "3D\nModeling"},
        {"x": 3, "y": 0, "label": "Drilling\nOptimization"},
        {"x": 4, "y": 0, "label": "Reports &\nRecommendations"}
    ]
    
    # Ajouter les nœuds
    for i, node in enumerate(nodes):
        fig.add_trace(go.Scatter(
            x=[node["x"]],
            y=[node["y"]],
            mode="markers+text",
            marker=dict(size=50, color=f"hsl({i*60}, 70%, 50%)"),
            text=node["label"],
            textposition="middle center",
            showlegend=False,
            hovertemplate=f"Step {i+1}<br>{node['label']}<extra></extra>"
        ))
    
    # Ajouter les flèches
    for i in range(len(nodes)-1):
        fig.add_annotation(
            x=nodes[i+1]["x"]-0.1,
            y=nodes[i+1]["y"],
            ax=nodes[i]["x"]+0.1,
            ay=nodes[i]["y"],
            arrowhead=2,
            arrowsize=1,
            arrowwidth=2,
            arrowcolor="gray"
        )
    
    fig.update_layout(
        title="Geological exploration workflow",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor="white",
        width=800,
        height=300
    )
    
    st.plotly_chart(fig, use_container_width=True)

def show_multimodal_analysis_page():
    """Affiche la page d'analyse multimodale"""
    
    # En-tête de section
    UIComponents.page_header(
        "Multimodal Analysis of Geological Data",
        "Processing and analysis of seismic, geophysical, satellite and text data",
        "analysis"
    )
    
    # Onglets pour différents types d'analyse avec icônes
    tab_names = [
        "Seismic Data", 
        "Geophysical Data", 
        "Satellite Images", 
        "Text Analysis",
        "Multimodal Fusion"
    ]
    
    tab_icons = ["seismic", "geophysical", "satellite", "text", "fusion"]
    
    tabs = UIComponents.create_tabs(tab_names, tab_icons)
    
    with tabs[0]:
        show_seismic_analysis()
    
    with tabs[1]:
        show_geophysical_analysis()
    
    with tabs[2]:
        show_satellite_analysis()
    
    with tabs[3]:
        show_text_analysis()
    
    with tabs[4]:
        show_multimodal_fusion()

def show_seismic_analysis():
    """Affiche l'analyse sismique"""
    
    # En-tête de section
    UIComponents.info_card(
        "Seismic Data Analysis",
        "Processing 2D/3D seismic data to extract geological attributes",
        "seismic",
        "blue"
    )
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### Analysis settings")
        
        # Paramètres de l'analyseur sismique
        sample_rate = st.number_input(
            "Sampling interval (s)", 
            min_value=0.001, 
            max_value=0.01, 
            value=0.004, 
            step=0.001,
            format="%.3f",
        )
        
        # Bouton pour charger des données
        uploaded_file = st.file_uploader(
            "Upload seismic data (SEG-Y)",
            type=['sgy', 'segy'],
            help="SEG-Y format required"
        )
        if st.button(":material/casino: Use the sample survey (NR-7 line 12)", use_container_width=True):
            st.session_state["seismic_sample"] = True
        has_data = uploaded_file is not None or st.session_state.get("seismic_sample")
        
        if has_data:
            st.success("File uploaded" if uploaded_file is not None else "Sample survey loaded", icon=":material/check_circle:")
            
            # Simuler l'analyse
            if st.button(":material/science: Analyze seismic data", type="primary"):
                with st.spinner("Analyzing..."):
                    # Simulation de l'analyse
                    progress_bar = st.progress(0)
                    for i in range(100):
                        progress_bar.progress(i + 1)
                    
                    st.success("Analysis complete", icon=":material/check_circle:")
                mission.complete("seismic")
    
    with col2:
        st.markdown("#### Analysis results")
        
        # Graphiques simulés
        if has_data:
            # Créer des données simulées
            t = np.linspace(0, 2, 1000)
            seismic_trace = np.sin(2*np.pi*10*t) * np.exp(-t) + 0.1*np.random.randn(1000)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=t, y=seismic_trace, mode='lines', name='Seismic trace'))
            fig.update_layout(
                title="Seismic profile",
                xaxis_title="Time (s)",
                yaxis_title="Amplitude",
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Attributs sismiques simulés
            col_a, col_b, col_c = st.columns(3)
            
            with col_a:
                st.metric("RMS envelope", "0.45", "0.02")
            with col_b:
                st.metric("Instantaneous frequency", "12.3 Hz", "-1.2 Hz")
            with col_c:
                st.metric("Coherence", "0.78", "0.05")

def show_geophysical_analysis():
    """Affiche l'analyse géophysique"""
    
    st.markdown("### :material/sensors: Geophysical Data Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### Data types")
        
        data_types = st.multiselect(
            "Select data types",
            ["Magnetic", "Gravity", "Electromagnetic", "Resistivity"],
            default=["Magnetic", "Gravity"]
        )
        
        # Paramètres de traitement
        st.markdown("#### Processing settings")
        filter_type = st.selectbox(
            "Filter type",
            ["Low-pass", "High-pass", "Band-pass", "None"]
        )
        
        if st.button(":material/science: Process geophysical data", type="primary"):
            st.success("Processing complete", icon=":material/check_circle:")
            mission.complete("geophysics")
    
    with col2:
        st.markdown("#### Geophysical maps")
        
        if data_types:
            # Créer des données simulées
            x = np.linspace(0, 1000, 50)
            y = np.linspace(0, 1000, 50)
            X, Y = np.meshgrid(x, y)
            
            # Anomalie magnétique simulée
            if "Magnetic" in data_types:
                Z_mag = 100 * np.exp(-((X-500)**2 + (Y-500)**2) / 100000) + 10*np.random.randn(50, 50)
                
                fig = go.Figure(data=go.Heatmap(
                    z=Z_mag,
                    x=x,
                    y=y,
                    colorscale='RdBu_r',
                    name='Magnetic anomaly'
                ))
                fig.update_layout(
                    title="Magnetic map",
                    xaxis_title="X (m)",
                    yaxis_title="Y (m)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Anomalie gravimétrique simulée
            if "Gravity" in data_types:
                Z_grav = 50 * np.exp(-((X-300)**2 + (Y-700)**2) / 80000) + 5*np.random.randn(50, 50)
                
                fig = go.Figure(data=go.Heatmap(
                    z=Z_grav,
                    x=x,
                    y=y,
                    colorscale='Viridis',
                    name='Gravity anomaly'
                ))
                fig.update_layout(
                    title="Gravity map",
                    xaxis_title="X (m)",
                    yaxis_title="Y (m)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)

def show_satellite_analysis():
    """Affiche l'analyse satellitaire"""
    
    st.markdown("### :material/satellite_alt: Satellite Image Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### Analysis settings")
        
        # Type d'image satellite
        satellite_type = st.selectbox(
            "Satellite",
            ["Landsat", "Sentinel", "WorldView", "SPOT"]
        )
        
        # Indices spectraux
        indices = st.multiselect(
            "Spectral indices to compute",
            ["NDVI", "NDWI", "Iron Oxide", "Clay Minerals", "Carbonate"],
            default=["NDVI", "Iron Oxide"]
        )
        
        if st.button(":material/satellite_alt: Analyze satellite image", type="primary"):
            st.success("Analysis complete", icon=":material/check_circle:")
            mission.complete("satellite")
    
    with col2:
        st.markdown("#### Analysis results")
        
        if indices:
            # Créer des données simulées
            x = np.linspace(0, 1000, 100)
            y = np.linspace(0, 1000, 100)
            X, Y = np.meshgrid(x, y)
            
            # NDVI simulé
            if "NDVI" in indices:
                ndvi = 0.3 + 0.4 * np.exp(-((X-400)**2 + (Y-600)**2) / 50000) + 0.1*np.random.randn(100, 100)
                ndvi = np.clip(ndvi, -1, 1)
                
                fig = go.Figure(data=go.Heatmap(
                    z=ndvi,
                    x=x,
                    y=y,
                    colorscale='RdYlGn',
                    zmin=-1,
                    zmax=1,
                    name='NDVI'
                ))
                fig.update_layout(
                    title="NDVI index",
                    xaxis_title="X (m)",
                    yaxis_title="Y (m)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Iron Oxide simulé
            if "Iron Oxide" in indices:
                iron_oxide = 2.0 + 1.5 * np.exp(-((X-600)**2 + (Y-300)**2) / 30000) + 0.2*np.random.randn(100, 100)
                
                fig = go.Figure(data=go.Heatmap(
                    z=iron_oxide,
                    x=x,
                    y=y,
                    colorscale='Reds',
                    name='Iron Oxide Index'
                ))
                fig.update_layout(
                    title="Iron Oxide Index",
                    xaxis_title="X (m)",
                    yaxis_title="Y (m)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)

def show_text_analysis():
    """Affiche l'analyse textuelle"""
    
    st.markdown("### :material/article: Text Analysis of Geological Reports")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### Documents")
        
        # Zone de texte pour saisie
        st.button(":material/description: Load the sample field report", use_container_width=True,
                  on_click=lambda: st.session_state.update(geo_text=mission.SAMPLE_REPORT))
        text_input = st.text_area(
            "Paste geological text",
            placeholder="Paste a geological report or description here...",
            height=200,
            key="geo_text",
        )
        
        # Ou upload de fichier
        uploaded_file = st.file_uploader(
            "Or upload a text file",
            type=['txt', 'pdf', 'docx']
        )
        
        if st.button(":material/article: Analyze text", type="primary"):
            if text_input or uploaded_file:
                st.success("Analysis complete", icon=":material/check_circle:")
                mission.complete("text")
            else:
                st.warning("Please paste some text or upload a file", icon=":material/warning:")
    
    with col2:
        st.markdown("#### Analysis results")
        
        if text_input or uploaded_file:
            # Simulation des résultats d'analyse
            st.markdown("##### Extracted geological entities")
            
            col_a, col_b = st.columns(2)
            
            with col_a:
                st.markdown("**Geological terms:**")
                st.write("- fault", "- intrusion", "- formation", "- alteration")
            
            with col_b:
                st.markdown("**Mineral terms:**")
                st.write("- quartz", "- pyrite", "- calcite", "- feldspar")
            
            # Concepts géologiques
            st.markdown("##### Detected geological concepts")
            
            concepts_data = {
                'Concept': ['Tectonics', 'Sedimentary', 'Metamorphic', 'Mineralization', 'Alteration'],
                'Score': [0.85, 0.72, 0.45, 0.68, 0.91]
            }
            
            fig = px.bar(
                concepts_data, 
                x='Concept', 
                y='Score',
                title="Geological concept scores",
                color='Score',
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig, use_container_width=True)

def show_multimodal_fusion():
    """Affiche la fusion multimodale"""
    
    st.markdown("### :material/merge: Multimodal Data Fusion")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### Fusion settings")
        
        fusion_method = st.selectbox(
            "Fusion method",
            ["Ensemble", "Neural network", "Hierarchical"]
        )
        
        data_sources = st.multiselect(
            "Data sources to fuse",
            ["Seismic", "Geophysics", "Satellite", "Text"],
            default=["Seismic", "Geophysics", "Satellite"]
        )
        
        if st.button(":material/merge: Run fusion", type="primary"):
            st.success("Fusion complete", icon=":material/check_circle:")
            mission.complete("fusion")
    
    with col2:
        st.markdown("#### Fusion results")
        
        if data_sources:
            # Simulation des résultats de fusion
            st.markdown("##### Confidence scores")
            
            confidence_data = {
                'Source': data_sources,
                'Confidence': [0.92, 0.87, 0.89, 0.78][:len(data_sources)]
            }
            
            fig = px.bar(
                confidence_data,
                x='Source',
                y='Confidence',
                title="Confidence by source",
                color='Confidence',
                color_continuous_scale='RdYlGn'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Recommandations
            st.markdown("##### Recommendations")
            st.info("""
            - **High confidence** in the predictions - exploration recommended
            - **Anomalies detected** - needs a closer look
            - **Areas of interest** found - high mineral potential
            """)

def show_3d_modeling_page():
    """Affiche la page de modélisation 3D"""
    
    st.markdown("## :material/deployed_code: Predictive 3D Subsurface Modeling")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### 3D model settings")
        
        # Résolution de la grille
        grid_resolution = st.slider(
            "Grid resolution",
            min_value=50,
            max_value=200,
            value=100,
            step=10
        )
        
        # Profondeur maximale
        max_depth = st.number_input(
            "Maximum depth (m)",
            min_value=100,
            max_value=5000,
            value=1000,
            step=100
        )
        
        # Propriétés à modéliser
        properties = st.multiselect(
            "Properties to model",
            ["Geological units", "Porosity", "Permeability", "Seismic velocity", "Density"],
            default=["Geological units", "Porosity", "Permeability"]
        )
        
        if st.button(":material/deployed_code: Build 3D model", type="primary"):
            with st.spinner("Modeling..."):
                # Simulation de la modélisation
                progress_bar = st.progress(0)
                for i in range(100):
                    progress_bar.progress(i + 1)
                
                st.success("3D model ready", icon=":material/check_circle:")
            mission.complete("model3d")
    
    with col2:
        st.markdown("#### 3D view")
        
        if properties:
            # Créer des données 3D simulées
            x = np.linspace(0, 1000, 50)
            y = np.linspace(0, 1000, 50)
            z = np.linspace(0, -max_depth, 25)
            X, Y, Z = np.meshgrid(x, y, z, indexing='ij')
            
            # Unités géologiques simulées
            if "Geological units" in properties:
                units = np.random.randint(1, 6, X.shape)
                
                fig = go.Figure(data=go.Volume(
                    x=X.flatten(),
                    y=Y.flatten(),
                    z=Z.flatten(),
                    value=units.flatten(),
                    isomin=1,
                    isomax=5,
                    opacity=0.3,
                    surface_count=5,
                    colorscale='Viridis'
                ))
                
                fig.update_layout(
                    title="3D model - geological units",
                    scene=dict(
                        xaxis_title="X (m)",
                        yaxis_title="Y (m)",
                        zaxis_title="Z (m)"
                    ),
                    height=500
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            # Coupes 2D
            st.markdown("##### Model slices")
            
            slice_axis = st.selectbox("Slice axis", ["X", "Y", "Z"])
            slice_index = st.slider("Slice index", 0, 49, 25)
            
            if slice_axis == "Z":
                slice_data = units[:, :, slice_index]
                fig = px.imshow(
                    slice_data,
                    title=f"Z slice at index {slice_index}",
                    color_continuous_scale='Viridis'
                )
                st.plotly_chart(fig, use_container_width=True)

def show_drilling_optimization_page():
    """Affiche la page d'optimisation des forages"""
    
    st.markdown("## :material/construction: Drilling Site Optimization")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("#### Optimization settings")
        
        # Nombre de puits
        n_wells = st.number_input(
            "Number of wells",
            min_value=1,
            max_value=20,
            value=5,
            step=1
        )
        
        # Budget total
        budget = st.number_input(
            "Total budget (€)",
            min_value=100000,
            max_value=10000000,
            value=1000000,
            step=100000
        )
        
        # Méthode d'optimisation
        method = st.selectbox(
            "Optimization method",
            ["Genetic algorithm", "K-means clustering", "Random sampling"]
        )
        
        # Coûts de forage
        st.markdown("#### Drilling costs")
        base_cost = st.number_input("Base cost (€)", value=100000, step=10000)
        depth_factor = st.number_input("Depth factor (€/m)", value=100, step=10)
        
        if st.button(":material/construction: Optimize drilling", type="primary"):
            with st.spinner("Optimizing..."):
                # Simulation de l'optimisation
                progress_bar = st.progress(0)
                for i in range(100):
                    progress_bar.progress(i + 1)
                
                st.success("Optimization complete", icon=":material/check_circle:")
            mission.complete("drilling")
    
    with col2:
        st.markdown("#### Optimization results")
        
        if n_wells and budget:
            # Simulation des résultats
            st.markdown("##### Optimal locations")
            
            # Données simulées
            np.random.seed(42)
            locations = np.random.uniform(0, 1000, (n_wells, 3))
            locations[:, 2] = -np.random.uniform(100, 1000, n_wells)  # Profondeurs
            
            scores = np.random.uniform(0.3, 0.9, n_wells)
            costs = base_cost + depth_factor * (-locations[:, 2]) + np.random.uniform(0, 50000, n_wells)
            
            # Tableau des résultats
            results_df = pd.DataFrame({
                'Well': range(1, n_wells + 1),
                'X (m)': locations[:, 0].round(1),
                'Y (m)': locations[:, 1].round(1),
                'Depth (m)': (-locations[:, 2]).round(1),
                'Score': scores.round(3),
                'Cost (€)': costs.round(0)
            })
            
            st.dataframe(results_df, use_container_width=True)
            
            # Graphiques
            col_a, col_b = st.columns(2)
            
            with col_a:
                fig = px.scatter(
                    results_df,
                    x='X (m)',
                    y='Y (m)',
                    size='Score',
                    color='Depth (m)',
                    title="Optimal locations",
                    color_continuous_scale='Viridis'
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col_b:
                fig = px.bar(
                    results_df,
                    x='Well',
                    y='Cost (€)',
                    title="Cost per well",
                    color='Score',
                    color_continuous_scale='RdYlGn'
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Métriques
            st.markdown("##### Optimization metrics")
            
            col_c, col_d, col_e = st.columns(3)
            
            with col_c:
                st.metric("Total cost", f"{costs.sum():,.0f} €")
            with col_d:
                st.metric("Average score", f"{scores.mean():.3f}")
            with col_e:
                st.metric("Efficiency", f"{scores.sum()/costs.sum()*1000000:.2f}")

def show_reports_page():
    """Affiche la page des rapports"""
    
    st.markdown("## :material/bar_chart: Reports")
    mission.complete("report")
    
    # Onglets pour différents types de rapports
    tab1, tab2, tab3, tab4 = st.tabs([
        ":material/analytics: Multimodal report", 
        ":material/deployed_code: 3D report", 
        ":material/construction: Drilling report",
        ":material/assignment: Global report"
    ])
    
    with tab1:
        show_multimodal_report()
    
    with tab2:
        show_3d_report()
    
    with tab3:
        show_drilling_report()
    
    with tab4:
        show_global_report()

def show_multimodal_report():
    """Affiche le rapport d'analyse multimodale"""
    
    st.markdown("### :material/analytics: Multimodal Analysis Report")
    
    # Métriques de synthèse
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Seismic data", "95%", "5%")
    with col2:
        st.metric("Geophysical data", "87%", "3%")
    with col3:
        st.metric("Satellite images", "92%", "8%")
    with col4:
        st.metric("Text analysis", "78%", "12%")
    
    # Graphiques de synthèse
    col1, col2 = st.columns(2)
    
    with col1:
        # Confiance par source
        sources = ['Seismic', 'Geophysics', 'Satellite', 'Text']
        confidence = [0.95, 0.87, 0.92, 0.78]
        
        fig = px.bar(
            x=sources,
            y=confidence,
            title="Confidence by data source",
            color=confidence,
            color_continuous_scale='RdYlGn'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Caractéristiques détectées
        features = ['Faults', 'Reservoirs', 'Minerals', 'Alterations']
        counts = [15, 8, 23, 12]
        
        fig = px.pie(
            values=counts,
            names=features,
            title="Detected geological features"
        )
        st.plotly_chart(fig, use_container_width=True)

def show_3d_report():
    """Affiche le rapport de modélisation 3D"""
    
    st.markdown("### :material/deployed_code: 3D Modeling Report")
    
    # Statistiques du modèle
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Grid points", "125,000", "25,000")
    with col2:
        st.metric("Geological units", "5", "2")
    with col3:
        st.metric("Modeled properties", "8", "3")
    
    # Distribution des unités géologiques
    st.markdown("#### Geological unit distribution")
    
    units_data = {
        'Unit': ['Fine sediments', 'Medium sediments', 'Coarse sediments', 'Consolidated rock', 'Fault zones'],
        'Percentage': [25.3, 18.7, 22.1, 28.9, 5.0]
    }
    
    fig = px.bar(
        units_data,
        x='Unit',
        y='Percentage',
        title="Geological unit distribution",
        color='Percentage',
        color_continuous_scale='Viridis'
    )
    fig.update_layout(xaxis_tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

def show_drilling_report():
    """Affiche le rapport d'optimisation des forages"""
    
    st.markdown("### :material/construction: Drilling Optimization Report")
    
    # Métriques d'optimisation
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Optimized wells", "5", "2")
    with col2:
        st.metric("Total cost", "850,000 €", "-15%")
    with col3:
        st.metric("Average score", "0.78", "0.12")
    with col4:
        st.metric("Savings", "150,000 €", "15%")
    
    # Analyse des risques
    st.markdown("#### Risk analysis")
    
    risk_data = {
        'Well': [1, 2, 3, 4, 5],
        'Risk': [0.2, 0.4, 0.1, 0.6, 0.3],
        'Cost (€)': [180000, 220000, 150000, 200000, 100000]
    }
    
    fig = px.scatter(
        risk_data,
        x='Risk',
        y='Cost (€)',
        size='Cost (€)',
        color='Risk',
        title="Risk per well",
        color_continuous_scale='Reds'
    )
    st.plotly_chart(fig, use_container_width=True)

def show_global_report():
    """Affiche le rapport global"""
    
    st.markdown("### :material/assignment: Global Exploration Report")
    
    # Résumé exécutif
    st.markdown("#### Executive summary")
    
    st.info("""
    **Goal reached**: the AI exploration system identified 5 optimal drilling
    sites, cutting costs by 15% compared with traditional methods. Average confidence
    in the predictions is 88%.
    """)
    
    # Recommandations
    st.markdown("#### Recommendations")
    
    recommendations = [
        ":material/check_circle: Drill the 5 selected wells",
        ":material/warning: Monitor well #4 closely (high risk)",
        ":material/bar_chart: Collect more data in the north-east area",
        ":material/sync: Re-evaluate in 6 months with new data"
    ]
    
    for rec in recommendations:
        st.write(rec)
    
    # Graphique de synthèse
    st.markdown("#### Results overview")
    
    # Créer un graphique radar
    categories = ['Confidence', 'Efficiency', 'Savings', 'Accuracy', 'Innovation']
    values = [88, 85, 90, 92, 95]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Performance'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=True,
        title="Overall system performance"
    )
    
    st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    create_streamlit_app()
