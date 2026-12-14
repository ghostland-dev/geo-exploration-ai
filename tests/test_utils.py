"""
Tests des utilitaires
"""

import pytest
from unittest.mock import patch, MagicMock
import tempfile
import os
import json
from src.utils.ui_components import UIComponents
from src.utils.styles import Styles
from src.utils.icons import Icons

class TestUIComponents:
    """Tests pour les composants UI"""
    
    def test_ui_components_initialization(self):
        """Test d'initialisation des composants UI"""
        ui_components = UIComponents()
        assert ui_components is not None
    
    def test_create_button(self):
        """Test de création de bouton"""
        ui_components = UIComponents()
        button = ui_components.create_button("Test Button", "primary")
        
        assert button is not None
        assert hasattr(button, 'text')
        assert hasattr(button, 'variant')
        assert button.text == "Test Button"
        assert button.variant == "primary"
    
    def test_create_input(self):
        """Test de création d'input"""
        ui_components = UIComponents()
        input_field = ui_components.create_input("Test Input", "text")
        
        assert input_field is not None
        assert hasattr(input_field, 'label')
        assert hasattr(input_field, 'type')
        assert input_field.label == "Test Input"
        assert input_field.type == "text"
    
    def test_create_card(self):
        """Test de création de carte"""
        ui_components = UIComponents()
        card = ui_components.create_card("Test Card", "Test content")
        
        assert card is not None
        assert hasattr(card, 'title')
        assert hasattr(card, 'content')
        assert card.title == "Test Card"
        assert card.content == "Test content"
    
    def test_create_modal(self):
        """Test de création de modal"""
        ui_components = UIComponents()
        modal = ui_components.create_modal("Test Modal", "Test content")
        
        assert modal is not None
        assert hasattr(modal, 'title')
        assert hasattr(modal, 'content')
        assert modal.title == "Test Modal"
        assert modal.content == "Test content"
    
    def test_create_table(self):
        """Test de création de tableau"""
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
        ui_components = UIComponents()
        fields = [
            {"name": "field1", "label": "Field 1", "type": "text"},
            {"name": "field2", "label": "Field 2", "type": "number"}
        ]
        
        form = ui_components.create_form(fields)
        
        assert form is not None
        assert hasattr(form, 'fields')
        assert form.fields == fields
    
    def test_create_navigation(self):
        """Test de création de navigation"""
        ui_components = UIComponents()
        nav_items = [
            {"label": "Home", "path": "/"},
            {"label": "Projects", "path": "/projects"},
            {"label": "Analysis", "path": "/analysis"}
        ]
        
        navigation = ui_components.create_navigation(nav_items)
        
        assert navigation is not None
        assert hasattr(navigation, 'items')
        assert navigation.items == nav_items
    
    def test_create_sidebar(self):
        """Test de création de sidebar"""
        ui_components = UIComponents()
        sidebar_items = [
            {"label": "Dashboard", "icon": "dashboard", "path": "/dashboard"},
            {"label": "Projects", "icon": "folder", "path": "/projects"},
            {"label": "Analysis", "icon": "chart", "path": "/analysis"}
        ]
        
        sidebar = ui_components.create_sidebar(sidebar_items)
        
        assert sidebar is not None
        assert hasattr(sidebar, 'items')
        assert sidebar.items == sidebar_items
    
    def test_create_footer(self):
        """Test de création de footer"""
        ui_components = UIComponents()
        footer_content = "© 2024 Geo-LLM. All rights reserved."
        
        footer = ui_components.create_footer(footer_content)
        
        assert footer is not None
        assert hasattr(footer, 'content')
        assert footer.content == footer_content

class TestStyles:
    """Tests pour les styles"""
    
    def test_styles_initialization(self):
        """Test d'initialisation des styles"""
        styles = Styles()
        assert styles is not None
    
    def test_get_theme(self):
        """Test de récupération du thème"""
        styles = Styles()
        theme = styles.get_theme()
        
        assert theme is not None
        assert "colors" in theme
        assert "typography" in theme
        assert "spacing" in theme
    
    def test_get_colors(self):
        """Test de récupération des couleurs"""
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
        styles = Styles()
        typography = styles.get_typography()
        
        assert typography is not None
        assert "font_family" in typography
        assert "font_sizes" in typography
        assert "font_weights" in typography
        assert "line_heights" in typography
    
    def test_get_spacing(self):
        """Test de récupération de l'espacement"""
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
        styles = Styles()
        animation = styles.get_animation()
        
        assert animation is not None
        assert "duration" in animation
        assert "easing" in animation
        assert "transitions" in animation
    
    def test_get_responsive_breakpoints(self):
        """Test de récupération des points de rupture responsifs"""
        styles = Styles()
        responsive_breakpoints = styles.get_responsive_breakpoints()
        
        assert responsive_breakpoints is not None
        assert "mobile" in responsive_breakpoints
        assert "tablet" in responsive_breakpoints
        assert "desktop" in responsive_breakpoints
        assert "wide" in responsive_breakpoints

class TestIcons:
    """Tests pour les icônes"""
    
    def test_icons_initialization(self):
        """Test d'initialisation des icônes"""
        icons = Icons()
        assert icons is not None
    
    def test_get_icon(self):
        """Test de récupération d'icône"""
        icons = Icons()
        icon = icons.get_icon("home")
        
        assert icon is not None
        assert hasattr(icon, 'name')
        assert hasattr(icon, 'path')
        assert icon.name == "home"
    
    def test_get_icon_list(self):
        """Test de récupération de la liste d'icônes"""
        icons = Icons()
        icon_list = icons.get_icon_list()
        
        assert icon_list is not None
        assert isinstance(icon_list, list)
        assert len(icon_list) > 0
    
    def test_get_icon_by_category(self):
        """Test de récupération d'icônes par catégorie"""
        icons = Icons()
        navigation_icons = icons.get_icon_by_category("navigation")
        
        assert navigation_icons is not None
        assert isinstance(navigation_icons, list)
        assert len(navigation_icons) > 0
    
    def test_get_icon_svg(self):
        """Test de récupération du SVG d'icône"""
        icons = Icons()
        svg = icons.get_icon_svg("home")
        
        assert svg is not None
        assert isinstance(svg, str)
        assert svg.startswith("<svg")
    
    def test_get_icon_png(self):
        """Test de récupération du PNG d'icône"""
        icons = Icons()
        png = icons.get_icon_png("home")
        
        assert png is not None
        assert isinstance(png, bytes)
        assert png.startswith(b'\x89PNG')
    
    def test_get_icon_size(self):
        """Test de récupération de la taille d'icône"""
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
        icons = Icons()
        color = icons.get_icon_color("home")
        
        assert color is not None
        assert isinstance(color, str)
        assert color.startswith("#")
    
    def test_get_icon_metadata(self):
        """Test de récupération des métadonnées d'icône"""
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
        icons = Icons()
        search_results = icons.search_icons("home")
        
        assert search_results is not None
        assert isinstance(search_results, list)
        assert len(search_results) > 0
        assert any("home" in result["name"].lower() for result in search_results)
    
    def test_get_icon_categories(self):
        """Test de récupération des catégories d'icônes"""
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
        icons = Icons()
        home_icons = icons.get_icon_by_tag("home")
        
        assert home_icons is not None
        assert isinstance(home_icons, list)
        assert len(home_icons) > 0
        assert any("home" in icon["name"].lower() for icon in home_icons)
    
    def test_get_icon_font(self):
        """Test de récupération de la police d'icônes"""
        icons = Icons()
        font = icons.get_icon_font()
        
        assert font is not None
        assert isinstance(font, str)
        assert font.endswith(".woff2") or font.endswith(".woff") or font.endswith(".ttf")
    
    def test_get_icon_css(self):
        """Test de récupération du CSS des icônes"""
        icons = Icons()
        css = icons.get_icon_css()
        
        assert css is not None
        assert isinstance(css, str)
        assert ".icon" in css
        assert "font-family" in css
        assert "content" in css
    
    def test_get_icon_js(self):
        """Test de récupération du JavaScript des icônes"""
        icons = Icons()
        js = icons.get_icon_js()
        
        assert js is not None
        assert isinstance(js, str)
        assert "function" in js
        assert "icon" in js
        assert "create" in js
