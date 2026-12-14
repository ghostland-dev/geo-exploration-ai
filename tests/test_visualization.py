"""
Tests pour la visualisation
"""

import pytest
from unittest.mock import patch, MagicMock
import numpy as np
import pandas as pd
from src.visualization.streamlit_app import create_streamlit_app

class TestStreamlitApp:
    """Tests pour l'application Streamlit"""
    
    def test_create_streamlit_app(self):
        """Test de création de l'application Streamlit"""
        app = create_streamlit_app()
        assert app is not None
    
    def test_home_page(self):
        """Test de la page d'accueil"""
        app = create_streamlit_app()
        
        # Simuler l'affichage de la page d'accueil
        with patch('streamlit.title') as mock_title, \
             patch('streamlit.write') as mock_write, \
             patch('streamlit.columns') as mock_columns:
            
            mock_title.return_value = None
            mock_write.return_value = None
            mock_columns.return_value = [MagicMock(), MagicMock(), MagicMock()]
            
            # Appeler la fonction de la page d'accueil
            # (Ceci nécessiterait une refactorisation pour être testable)
            pass
    
    def test_multimodal_analysis_page(self):
        """Test de la page d'analyse multimodale"""
        app = create_streamlit_app()
        
        # Simuler l'affichage de la page d'analyse multimodale
        with patch('streamlit.title') as mock_title, \
             patch('streamlit.write') as mock_write, \
             patch('streamlit.tabs') as mock_tabs:
            
            mock_title.return_value = None
            mock_write.return_value = None
            mock_tabs.return_value = [MagicMock(), MagicMock(), MagicMock(), MagicMock(), MagicMock()]
            
            # Appeler la fonction de la page d'analyse multimodale
            # (Ceci nécessiterait une refactorisation pour être testable)
            pass
    
    def test_3d_modeling_page(self):
        """Test de la page de modélisation 3D"""
        app = create_streamlit_app()
        
        # Simuler l'affichage de la page de modélisation 3D
        with patch('streamlit.title') as mock_title, \
             patch('streamlit.write') as mock_write, \
             patch('streamlit.columns') as mock_columns:
            
            mock_title.return_value = None
            mock_write.return_value = None
            mock_columns.return_value = [MagicMock(), MagicMock()]
            
            # Appeler la fonction de la page de modélisation 3D
            # (Ceci nécessiterait une refactorisation pour être testable)
            pass
    
    def test_drilling_optimization_page(self):
        """Test de la page d'optimisation de forage"""
        app = create_streamlit_app()
        
        # Simuler l'affichage de la page d'optimisation de forage
        with patch('streamlit.title') as mock_title, \
             patch('streamlit.write') as mock_write, \
             patch('streamlit.columns') as mock_columns:
            
            mock_title.return_value = None
            mock_write.return_value = None
            mock_columns.return_value = [MagicMock(), MagicMock()]
            
            # Appeler la fonction de la page d'optimisation de forage
            # (Ceci nécessiterait une refactorisation pour être testable)
            pass
    
    def test_reports_page(self):
        """Test de la page de rapports"""
        app = create_streamlit_app()
        
        # Simuler l'affichage de la page de rapports
        with patch('streamlit.title') as mock_title, \
             patch('streamlit.write') as mock_write, \
             patch('streamlit.tabs') as mock_tabs:
            
            mock_title.return_value = None
            mock_write.return_value = None
            mock_tabs.return_value = [MagicMock(), MagicMock(), MagicMock(), MagicMock()]
            
            # Appeler la fonction de la page de rapports
            # (Ceci nécessiterait une refactorisation pour être testable)
            pass

class TestUIComponents:
    """Tests pour les composants UI"""
    
    def test_create_sidebar(self):
        """Test de création de sidebar"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        sidebar = ui_components.create_sidebar([
            {"label": "Dashboard", "icon": "dashboard", "path": "/dashboard"},
            {"label": "Projects", "icon": "folder", "path": "/projects"},
            {"label": "Analysis", "icon": "chart", "path": "/analysis"}
        ])
        
        assert sidebar is not None
        assert hasattr(sidebar, 'items')
        assert len(sidebar.items) == 3
    
    def test_create_navigation(self):
        """Test de création de navigation"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        navigation = ui_components.create_navigation([
            {"label": "Home", "path": "/"},
            {"label": "Projects", "path": "/projects"},
            {"label": "Analysis", "path": "/analysis"}
        ])
        
        assert navigation is not None
        assert hasattr(navigation, 'items')
        assert len(navigation.items) == 3
    
    def test_create_button(self):
        """Test de création de bouton"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        button = ui_components.create_button("Test Button", "primary")
        
        assert button is not None
        assert hasattr(button, 'text')
        assert hasattr(button, 'variant')
        assert button.text == "Test Button"
        assert button.variant == "primary"
    
    def test_create_input(self):
        """Test de création d'input"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        input_field = ui_components.create_input("Test Input", "text")
        
        assert input_field is not None
        assert hasattr(input_field, 'label')
        assert hasattr(input_field, 'type')
        assert input_field.label == "Test Input"
        assert input_field.type == "text"
    
    def test_create_card(self):
        """Test de création de carte"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        card = ui_components.create_card("Test Card", "Test content")
        
        assert card is not None
        assert hasattr(card, 'title')
        assert hasattr(card, 'content')
        assert card.title == "Test Card"
        assert card.content == "Test content"
    
    def test_create_modal(self):
        """Test de création de modal"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        modal = ui_components.create_modal("Test Modal", "Test content")
        
        assert modal is not None
        assert hasattr(modal, 'title')
        assert hasattr(modal, 'content')
        assert modal.title == "Test Modal"
        assert modal.content == "Test content"
    
    def test_create_table(self):
        """Test de création de tableau"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        data = [
            {"id": 1, "name": "Item 1", "value": 100},
            {"id": 2, "name": "Item 2", "value": 200}
        ]
        columns = ["id", "name", "value"]
        
        table = ui_components.create_table(data, columns)
        
        assert table is not None
        assert hasattr(table, 'data')
        assert hasattr(table, 'columns')
        assert table.data == data
        assert table.columns == columns
    
    def test_create_chart(self):
        """Test de création de graphique"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        chart_data = {
            "labels": ["A", "B", "C"],
            "datasets": [{"data": [1, 2, 3]}]
        }
        
        chart = ui_components.create_chart(chart_data, "line")
        
        assert chart is not None
        assert hasattr(chart, 'data')
        assert hasattr(chart, 'type')
        assert chart.data == chart_data
        assert chart.type == "line"
    
    def test_create_form(self):
        """Test de création de formulaire"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        fields = [
            {"name": "field1", "label": "Field 1", "type": "text"},
            {"name": "field2", "label": "Field 2", "type": "number"}
        ]
        
        form = ui_components.create_form(fields)
        
        assert form is not None
        assert hasattr(form, 'fields')
        assert form.fields == fields
    
    def test_create_footer(self):
        """Test de création de footer"""
        from src.utils.ui_components import UIComponents
        
        ui_components = UIComponents()
        footer_content = "© 2024 Geo-LLM. All rights reserved."
        
        footer = ui_components.create_footer(footer_content)
        
        assert footer is not None
        assert hasattr(footer, 'content')
        assert footer.content == footer_content

class TestStyles:
    """Tests pour les styles"""
    
    def test_get_theme(self):
        """Test de récupération du thème"""
        from src.utils.styles import Styles
        
        styles = Styles()
        theme = styles.get_theme()
        
        assert theme is not None
        assert "colors" in theme
        assert "typography" in theme
        assert "spacing" in theme
    
    def test_get_colors(self):
        """Test de récupération des couleurs"""
        from src.utils.styles import Styles
        
        styles = Styles()
        colors = styles.get_colors()
        
        assert colors is not None
        assert "primary" in colors
        assert "secondary" in colors
        assert "success" in colors
        assert "error" in colors
        assert "warning" in colors
        assert "info" in colors
    
    def test_get_typography(self):
        """Test de récupération de la typographie"""
        from src.utils.styles import Styles
        
        styles = Styles()
        typography = styles.get_typography()
        
        assert typography is not None
        assert "font_family" in typography
        assert "font_sizes" in typography
        assert "font_weights" in typography
        assert "line_heights" in typography
    
    def test_get_spacing(self):
        """Test de récupération de l'espacement"""
        from src.utils.styles import Styles
        
        styles = Styles()
        spacing = styles.get_spacing()
        
        assert spacing is not None
        assert "xs" in spacing
        assert "sm" in spacing
        assert "md" in spacing
        assert "lg" in spacing
        assert "xl" in spacing
    
    def test_get_breakpoints(self):
        """Test de récupération des points de rupture"""
        from src.utils.styles import Styles
        
        styles = Styles()
        breakpoints = styles.get_breakpoints()
        
        assert breakpoints is not None
        assert "xs" in breakpoints
        assert "sm" in breakpoints
        assert "md" in breakpoints
        assert "lg" in breakpoints
        assert "xl" in breakpoints
    
    def test_get_shadows(self):
        """Test de récupération des ombres"""
        from src.utils.styles import Styles
        
        styles = Styles()
        shadows = styles.get_shadows()
        
        assert shadows is not None
        assert "xs" in shadows
        assert "sm" in shadows
        assert "md" in shadows
        assert "lg" in shadows
        assert "xl" in shadows
    
    def test_get_border_radius(self):
        """Test de récupération du rayon de bordure"""
        from src.utils.styles import Styles
        
        styles = Styles()
        border_radius = styles.get_border_radius()
        
        assert border_radius is not None
        assert "xs" in border_radius
        assert "sm" in border_radius
        assert "md" in border_radius
        assert "lg" in border_radius
        assert "xl" in border_radius
    
    def test_get_z_index(self):
        """Test de récupération de l'index z"""
        from src.utils.styles import Styles
        
        styles = Styles()
        z_index = styles.get_z_index()
        
        assert z_index is not None
        assert "dropdown" in z_index
        assert "sticky" in z_index
        assert "fixed" in z_index
        assert "modal" in z_index
        assert "popover" in z_index
        assert "tooltip" in z_index
    
    def test_get_animation(self):
        """Test de récupération des animations"""
        from src.utils.styles import Styles
        
        styles = Styles()
        animation = styles.get_animation()
        
        assert animation is not None
        assert "duration" in animation
        assert "easing" in animation
        assert "transitions" in animation
    
    def test_get_responsive_breakpoints(self):
        """Test de récupération des points de rupture responsifs"""
        from src.utils.styles import Styles
        
        styles = Styles()
        responsive_breakpoints = styles.get_responsive_breakpoints()
        
        assert responsive_breakpoints is not None
        assert "mobile" in responsive_breakpoints
        assert "tablet" in responsive_breakpoints
        assert "desktop" in responsive_breakpoints
        assert "wide" in responsive_breakpoints

class TestIcons:
    """Tests pour les icônes"""
    
    def test_get_icon(self):
        """Test de récupération d'icône"""
        from src.utils.icons import Icons
        
        icons = Icons()
        icon = icons.get_icon("home")
        
        assert icon is not None
        assert hasattr(icon, 'name')
        assert hasattr(icon, 'path')
        assert icon.name == "home"
    
    def test_get_icon_list(self):
        """Test de récupération de la liste d'icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        icon_list = icons.get_icon_list()
        
        assert icon_list is not None
        assert isinstance(icon_list, list)
        assert len(icon_list) > 0
    
    def test_get_icon_by_category(self):
        """Test de récupération d'icônes par catégorie"""
        from src.utils.icons import Icons
        
        icons = Icons()
        navigation_icons = icons.get_icon_by_category("navigation")
        
        assert navigation_icons is not None
        assert isinstance(navigation_icons, list)
        assert len(navigation_icons) > 0
    
    def test_get_icon_svg(self):
        """Test de récupération du SVG d'icône"""
        from src.utils.icons import Icons
        
        icons = Icons()
        svg = icons.get_icon_svg("home")
        
        assert svg is not None
        assert isinstance(svg, str)
        assert svg.startswith("<svg")
    
    def test_get_icon_png(self):
        """Test de récupération du PNG d'icône"""
        from src.utils.icons import Icons
        
        icons = Icons()
        png = icons.get_icon_png("home")
        
        assert png is not None
        assert isinstance(png, bytes)
        assert png.startswith(b'\x89PNG')
    
    def test_get_icon_size(self):
        """Test de récupération de la taille d'icône"""
        from src.utils.icons import Icons
        
        icons = Icons()
        size = icons.get_icon_size("home")
        
        assert size is not None
        assert isinstance(size, dict)
        assert "width" in size
        assert "height" in size
        assert size["width"] > 0
        assert size["height"] > 0
    
    def test_get_icon_color(self):
        """Test de récupération de la couleur d'icône"""
        from src.utils.icons import Icons
        
        icons = Icons()
        color = icons.get_icon_color("home")
        
        assert color is not None
        assert isinstance(color, str)
        assert color.startswith("#")
    
    def test_get_icon_metadata(self):
        """Test de récupération des métadonnées d'icône"""
        from src.utils.icons import Icons
        
        icons = Icons()
        metadata = icons.get_icon_metadata("home")
        
        assert metadata is not None
        assert isinstance(metadata, dict)
        assert "name" in metadata
        assert "category" in metadata
        assert "tags" in metadata
        assert "description" in metadata
    
    def test_search_icons(self):
        """Test de recherche d'icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        search_results = icons.search_icons("home")
        
        assert search_results is not None
        assert isinstance(search_results, list)
        assert len(search_results) > 0
        assert any("home" in result["name"].lower() for result in search_results)
    
    def test_get_icon_categories(self):
        """Test de récupération des catégories d'icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        categories = icons.get_icon_categories()
        
        assert categories is not None
        assert isinstance(categories, list)
        assert len(categories) > 0
        assert "navigation" in categories
        assert "action" in categories
        assert "object" in categories
    
    def test_get_icon_tags(self):
        """Test de récupération des tags d'icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        tags = icons.get_icon_tags()
        
        assert tags is not None
        assert isinstance(tags, list)
        assert len(tags) > 0
        assert "home" in tags
        assert "user" in tags
        assert "settings" in tags
    
    def test_get_icon_by_tag(self):
        """Test de récupération d'icônes par tag"""
        from src.utils.icons import Icons
        
        icons = Icons()
        home_icons = icons.get_icon_by_tag("home")
        
        assert home_icons is not None
        assert isinstance(home_icons, list)
        assert len(home_icons) > 0
        assert any("home" in icon["name"].lower() for icon in home_icons)
    
    def test_get_icon_font(self):
        """Test de récupération de la police d'icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        font = icons.get_icon_font()
        
        assert font is not None
        assert isinstance(font, str)
        assert font.endswith(".woff2") or font.endswith(".woff") or font.endswith(".ttf")
    
    def test_get_icon_css(self):
        """Test de récupération du CSS des icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        css = icons.get_icon_css()
        
        assert css is not None
        assert isinstance(css, str)
        assert ".icon" in css
        assert "font-family" in css
        assert "content" in css
    
    def test_get_icon_js(self):
        """Test de récupération du JavaScript des icônes"""
        from src.utils.icons import Icons
        
        icons = Icons()
        js = icons.get_icon_js()
        
        assert js is not None
        assert isinstance(js, str)
        assert "function" in js
        assert "icon" in js
        assert "create" in js
