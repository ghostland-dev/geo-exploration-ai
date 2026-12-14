"""
Composants d'interface utilisateur améliorés
Améliore l'expérience utilisateur avec des composants modernes
"""

import streamlit as st
import time
from typing import Optional, List, Dict, Any
from .icons import Icons, create_status_icon

class UIComponents:
    """Composants d'interface utilisateur modernes"""
    
    @staticmethod
    def page_header(title: str, subtitle: str = "", icon: str = "info"):
        """Crée un en-tête de page moderne"""
        st.markdown(f"""
        <div style="
            background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
            padding: 2rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        ">
            <h1 style="color: white; margin: 0; font-size: 2.5rem; font-weight: 700;">
                {Icons.display_icon(icon, title, 30)}
            </h1>
            {f'<p style="color: #e8f4fd; margin: 0.5rem 0 0 0; font-size: 1.2rem;">{subtitle}</p>' if subtitle else ''}
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def info_card(title: str, content: str, icon: str = "info", color: str = "blue"):
        """Crée une carte d'information"""
        colors = {
            "blue": "#3498db",
            "green": "#2ecc71",
            "orange": "#f39c12",
            "red": "#e74c3c",
            "purple": "#9b59b6"
        }
        
        st.markdown(f"""
        <div style="
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            border-left: 4px solid {colors.get(color, colors['blue'])};
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            margin: 1rem 0;
        ">
            <h3 style="color: {colors.get(color, colors['blue'])}; margin: 0 0 1rem 0;">
                {Icons.display_icon(icon, title, 20)}
            </h3>
            <p style="margin: 0; color: #555; line-height: 1.6;">{content}</p>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def progress_bar_with_text(progress: float, text: str, color: str = "blue"):
        """Barre de progression avec texte"""
        colors = {
            "blue": "#3498db",
            "green": "#2ecc71",
            "orange": "#f39c12",
            "red": "#e74c3c"
        }
        
        st.markdown(f"""
        <div style="margin: 1rem 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="font-weight: 600;">{text}</span>
                <span style="color: #666;">{progress:.1f}%</span>
            </div>
            <div style="
                background: #ecf0f1;
                border-radius: 10px;
                height: 8px;
                overflow: hidden;
            ">
                <div style="
                    background: {colors.get(color, colors['blue'])};
                    height: 100%;
                    width: {progress}%;
                    transition: width 0.3s ease;
                "></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def metric_card(title: str, value: str, change: str = "", icon: str = "chart"):
        """Carte de métrique"""
        change_color = "green" if change.startswith("+") else "red" if change.startswith("-") else "gray"
        
        st.markdown(f"""
        <div style="
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            text-align: center;
            margin: 0.5rem;
        ">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">
                {Icons.display_icon(icon, "", 30)}
            </div>
            <h3 style="margin: 0; color: #2c3e50; font-size: 1.1rem;">{title}</h3>
            <p style="margin: 0.5rem 0; font-size: 2rem; font-weight: bold; color: #34495e;">{value}</p>
            {f'<p style="margin: 0; color: {change_color}; font-size: 0.9rem;">{change}</p>' if change else ''}
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def loading_spinner(text: str = "Loading..."):
        """Affiche un spinner de chargement"""
        with st.spinner(f"{Icons.LOADING} {text}"):
            time.sleep(0.1)
    
    @staticmethod
    def success_message(message: str):
        """Affiche un message de succès"""
        st.success(f"{Icons.SUCCESS} {message}")
    
    @staticmethod
    def error_message(message: str):
        """Affiche un message d'erreur"""
        st.error(f"{Icons.ERROR} {message}")
    
    @staticmethod
    def warning_message(message: str):
        """Affiche un message d'avertissement"""
        st.warning(f"{Icons.WARNING} {message}")
    
    @staticmethod
    def info_message(message: str):
        """Affiche un message d'information"""
        st.info(f"{Icons.INFO} {message}")
    
    @staticmethod
    def create_tabs(tab_names: List[str], icons: List[str] = None) -> List[Any]:
        """Crée des onglets avec icônes"""
        if icons is None:
            icons = ["info"] * len(tab_names)
        
        tab_labels = [f"{Icons.display_icon(icons[i], name, 16)}" for i, name in enumerate(tab_names)]
        return st.tabs(tab_labels)
    
    @staticmethod
    def sidebar_section(title: str, icon: str = "info"):
        """Crée une section dans la sidebar"""
        st.sidebar.markdown(f"""
        <div style="
            background: #f8f9fa;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
            border-left: 3px solid #3498db;
        ">
            <h4 style="margin: 0; color: #2c3e50;">
                {Icons.display_icon(icon, title, 16)}
            </h4>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def data_upload_area(title: str, file_types: List[str], icon: str = "upload"):
        """Zone de téléchargement de données"""
        st.markdown(f"""
        <div style="
            border: 2px dashed #3498db;
            border-radius: 10px;
            padding: 2rem;
            text-align: center;
            background: #f8f9fa;
            margin: 1rem 0;
        ">
            <div style="font-size: 3rem; margin-bottom: 1rem;">
                {Icons.display_icon(icon, "", 40)}
            </div>
            <h3 style="color: #2c3e50; margin: 0 0 0.5rem 0;">{title}</h3>
            <p style="color: #7f8c8d; margin: 0;">Supported types: {', '.join(file_types)}</p>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def create_button(button_text: str, icon: str = "button", key: str = None, 
                     button_type: str = "primary") -> bool:
        """Crée un bouton stylisé"""
        button_styles = {
            "primary": "background: #3498db; color: white;",
            "secondary": "background: #95a5a6; color: white;",
            "success": "background: #2ecc71; color: white;",
            "danger": "background: #e74c3c; color: white;",
            "warning": "background: #f39c12; color: white;"
        }
        
        style = button_styles.get(button_type, button_styles["primary"])
        
        return st.button(
            f"{Icons.display_icon(icon, button_text, 16)}",
            key=key,
            help=f"Click to {button_text.lower()}"
        )
    
    @staticmethod
    def create_expander(title: str, icon: str = "expand", expanded: bool = False):
        """Crée un expander avec icône"""
        return st.expander(f"{Icons.display_icon(icon, title, 16)}", expanded=expanded)
    
    @staticmethod
    def create_selectbox(label: str, options: List[str], icon: str = "select", 
                        help_text: str = None) -> str:
        """Crée une selectbox avec icône"""
        return st.selectbox(
            f"{Icons.display_icon(icon, label, 16)}",
            options,
            help=help_text
        )
    
    @staticmethod
    def create_slider(label: str, min_value: float, max_value: float, 
                     value: float, icon: str = "slider", 
                     help_text: str = None) -> float:
        """Crée un slider avec icône"""
        return st.slider(
            f"{Icons.display_icon(icon, label, 16)}",
            min_value=min_value,
            max_value=max_value,
            value=value,
            help=help_text
        )
