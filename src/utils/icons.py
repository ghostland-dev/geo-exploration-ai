"""
Module d'icônes pour l'interface utilisateur
Remplace les emojis par des icônes modernes
"""

import streamlit as st

class Icons:
    """Classe pour gérer les icônes de l'interface"""
    
    # Icônes principales
    HOME = "🏠"
    ANALYSIS = "📊"
    MODELING = "🔬"
    DRILLING = "⛏️"
    REPORTS = "📋"
    SETTINGS = "⚙️"
    
    # Icônes de statut
    SUCCESS = "✅"
    ERROR = "❌"
    WARNING = "⚠️"
    INFO = "ℹ️"
    LOADING = "⏳"
    
    # Icônes de données
    SEISMIC = "🌊"
    GEOPHYSICAL = "🧲"
    SATELLITE = "🛰️"
    TEXT = "📝"
    FUSION = "🔗"
    
    # Icônes 3D
    CUBE = "📦"
    LAYERS = "📚"
    GRID = "🔲"
    VOLUME = "📊"
    
    # Icônes de forage
    DRILL = "⛏️"
    LOCATION = "📍"
    TARGET = "🎯"
    OPTIMIZATION = "📈"
    
    # Icônes de visualisation
    CHART = "📊"
    GRAPH = "📈"
    MAP = "🗺️"
    IMAGE = "🖼️"
    
    @staticmethod
    def get_icon(icon_name: str, size: int = 20) -> str:
        """Récupère une icône"""
        return Icons._fallback_icons.get(icon_name, "•")
    
    @staticmethod
    def display_icon(icon_name: str, text: str = "", size: int = 20) -> str:
        """Affiche une icône avec du texte"""
        icon = Icons.get_icon(icon_name, size)
        if text:
            return f"{icon} {text}"
        return icon
    
    # Icônes de fallback
    _fallback_icons = {
        'home': '🏠',
        'analysis': '📊',
        'modeling': '🔬',
        'drilling': '⛏️',
        'reports': '📋',
        'settings': '⚙️',
        'success': '✅',
        'error': '❌',
        'warning': '⚠️',
        'info': 'ℹ️',
        'loading': '⏳',
        'seismic': '🌊',
        'geophysical': '🧲',
        'satellite': '🛰️',
        'text': '📝',
        'fusion': '🔗',
        'cube': '📦',
        'layers': '📚',
        'grid': '🔲',
        'volume': '📊',
        'drill': '⛏️',
        'location': '📍',
        'target': '🎯',
        'optimization': '📈',
        'chart': '📊',
        'graph': '📈',
        'map': '🗺️',
        'image': '🖼️'
    }

def create_sidebar_icon(icon_name: str, text: str) -> str:
    """Crée une icône pour la sidebar"""
    return Icons.display_icon(icon_name, text)

def create_status_icon(status: str) -> str:
    """Crée une icône de statut"""
    status_icons = {
        'success': Icons.SUCCESS,
        'error': Icons.ERROR,
        'warning': Icons.WARNING,
        'info': Icons.INFO,
        'loading': Icons.LOADING
    }
    return status_icons.get(status, Icons.INFO)

def create_data_type_icon(data_type: str) -> str:
    """Crée une icône selon le type de données"""
    type_icons = {
        'seismic': Icons.SEISMIC,
        'geophysical': Icons.GEOPHYSICAL,
        'satellite': Icons.SATELLITE,
        'text': Icons.TEXT,
        'fusion': Icons.FUSION
    }
    return type_icons.get(data_type, Icons.INFO)
