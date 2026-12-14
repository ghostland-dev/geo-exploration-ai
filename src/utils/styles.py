"""
Styles CSS personnalisés pour l'interface utilisateur
Améliore l'apparence et l'expérience utilisateur
"""

def get_custom_css():
    """Retourne le CSS personnalisé pour l'application"""
    return """
    <style>
    /* Styles généraux */
    .main {
        padding-top: 2rem;
    }
    
    /* En-têtes personnalisés */
    .custom-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    
    .custom-header h1 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .custom-header p {
        color: #e8f4fd;
        margin: 0.5rem 0 0 0;
        font-size: 1.2rem;
    }
    
    /* Cartes d'information */
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #3498db;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    .info-card h3 {
        color: #3498db;
        margin: 0 0 1rem 0;
    }
    
    .info-card p {
        margin: 0;
        color: #555;
        line-height: 1.6;
    }
    
    /* Cartes de métriques */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        text-align: center;
        margin: 0.5rem;
    }
    
    .metric-card h3 {
        margin: 0;
        color: #2c3e50;
        font-size: 1.1rem;
    }
    
    .metric-card .value {
        margin: 0.5rem 0;
        font-size: 2rem;
        font-weight: bold;
        color: #34495e;
    }
    
    .metric-card .change {
        margin: 0;
        font-size: 0.9rem;
    }
    
    /* Barres de progression */
    .progress-container {
        margin: 1rem 0;
    }
    
    .progress-header {
        display: flex;
        justify-content: space-between;
        margin-bottom: 0.5rem;
    }
    
    .progress-bar {
        background: #ecf0f1;
        border-radius: 10px;
        height: 8px;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        transition: width 0.3s ease;
    }
    
    /* Sidebar */
    .sidebar-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    
    .sidebar-header h2 {
        color: white;
        margin: 0;
    }
    
    /* Boutons personnalisés */
    .custom-button {
        background: #3498db;
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 5px;
        cursor: pointer;
        font-size: 1rem;
        transition: background 0.3s ease;
    }
    
    .custom-button:hover {
        background: #2980b9;
    }
    
    .custom-button.success {
        background: #2ecc71;
    }
    
    .custom-button.success:hover {
        background: #27ae60;
    }
    
    .custom-button.warning {
        background: #f39c12;
    }
    
    .custom-button.warning:hover {
        background: #e67e22;
    }
    
    .custom-button.danger {
        background: #e74c3c;
    }
    
    .custom-button.danger:hover {
        background: #c0392b;
    }
    
    /* Messages de statut */
    .status-message {
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .status-success {
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .status-error {
        background-color: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
    
    .status-warning {
        background-color: #fff3cd;
        color: #856404;
        border: 1px solid #ffeaa7;
    }
    
    .status-info {
        background-color: #d1ecf1;
        color: #0c5460;
        border: 1px solid #bee5eb;
    }
    
    /* Onglets personnalisés */
    .tab-container {
        margin: 1rem 0;
    }
    
    /* Zones de téléchargement */
    .upload-area {
        border: 2px dashed #3498db;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background: #f8f9fa;
        margin: 1rem 0;
    }
    
    .upload-area h3 {
        color: #2c3e50;
        margin: 0 0 0.5rem 0;
    }
    
    .upload-area p {
        color: #7f8c8d;
        margin: 0;
    }
    
    /* Grilles et colonnes */
    .grid-container {
        display: grid;
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .grid-2 {
        grid-template-columns: 1fr 1fr;
    }
    
    .grid-3 {
        grid-template-columns: 1fr 1fr 1fr;
    }
    
    .grid-4 {
        grid-template-columns: 1fr 1fr 1fr 1fr;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease-in;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    .pulse {
        animation: pulse 2s infinite;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .grid-2, .grid-3, .grid-4 {
            grid-template-columns: 1fr;
        }
        
        .custom-header h1 {
            font-size: 2rem;
        }
        
        .metric-card {
            margin: 0.25rem;
        }
    }
    
    /* Scrollbar personnalisée */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #3498db;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #2980b9;
    }
    
    /* Icônes */
    .icon {
        display: inline-block;
        margin-right: 0.5rem;
        vertical-align: middle;
    }
    
    .icon-large {
        font-size: 2rem;
    }
    
    .icon-medium {
        font-size: 1.5rem;
    }
    
    .icon-small {
        font-size: 1rem;
    }
    </style>
    """

def apply_custom_styles():
    """Applique les styles personnalisés à l'application"""
    import streamlit as st
    st.markdown(get_custom_css(), unsafe_allow_html=True)
