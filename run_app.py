#!/usr/bin/env python3
"""
Script de lancement de l'application Streamlit
Exploration Géologique et Minière Avancée
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Lance l'application Streamlit"""
    
    # Vérifier que Streamlit est installé
    try:
        import streamlit
        print(f"✅ Streamlit {streamlit.__version__} détecté")
    except ImportError:
        print("❌ Streamlit n'est pas installé")
        print("Installez-le avec: pip install streamlit")
        sys.exit(1)
    
    # Chemin vers l'application
    app_path = Path(__file__).parent / "app.py"
    
    if not app_path.exists():
        print(f"❌ Fichier d'application non trouvé: {app_path}")
        sys.exit(1)
    
    print("🚀 Lancement de l'application d'exploration géologique...")
    print("📱 L'application sera accessible sur: http://localhost:8501")
    print("⏹️  Appuyez sur Ctrl+C pour arrêter l'application")
    print("-" * 60)
    
    try:
        # Lancer Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            str(app_path),
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application arrêtée par l'utilisateur")
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
