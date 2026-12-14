#!/usr/bin/env python3
"""
Application principale pour l'exploration géologique et minière
Point d'entrée pour lancer l'interface Streamlit
"""

import sys
import os
from pathlib import Path

# Ajouter le chemin du projet
project_root = Path(__file__).parent
sys.path.append(str(project_root))

from src.visualization.streamlit_app import create_streamlit_app

if __name__ == "__main__":
    create_streamlit_app()
