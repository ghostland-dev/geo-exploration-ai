#!/usr/bin/env python3
"""
Démonstration de l'application React d'exploration géologique
Lance l'application et affiche les informations
"""

import subprocess
import time
import webbrowser
import os
import sys
from pathlib import Path

def main():
    """Démonstration de l'application React"""
    print("🌍 Démonstration de l'Application React d'Exploration Géologique")
    print("=" * 70)
    
    # Vérifier que l'application React est construite
    frontend_build = Path(__file__).parent / "frontend" / "build"
    if not frontend_build.exists():
        print("❌ L'application React n'est pas construite.")
        print("🔨 Construction de l'application...")
        
        try:
            result = subprocess.run(
                ['npm', 'run', 'build'],
                cwd=Path(__file__).parent / "frontend",
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                print(f"❌ Erreur lors de la construction: {result.stderr}")
                return
            print("✅ Application React construite avec succès")
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return
    
    # Démarrer le serveur de développement React
    print("🚀 Démarrage du serveur de développement React...")
    
    try:
        # Démarrer React en arrière-plan
        react_process = subprocess.Popen(
            ['npm', 'start'],
            cwd=Path(__file__).parent / "frontend",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Attendre que React démarre
        print("⏳ Attente du démarrage de React...")
        time.sleep(10)
        
        # Vérifier que React fonctionne
        try:
            import requests
            response = requests.get('http://localhost:3000', timeout=5)
            if response.status_code == 200:
                print("✅ Application React démarrée avec succès!")
                print("📱 URL: http://localhost:3000")
            else:
                print("⚠️  Application React en cours de démarrage...")
        except ImportError:
            print("⚠️  Module requests non disponible, vérification manuelle nécessaire")
        except Exception:
            print("⚠️  Vérification de l'état de l'application...")
        
        print("\n🎉 Application React d'Exploration Géologique")
        print("=" * 50)
        print("📱 Frontend React: http://localhost:3000")
        print("🔧 Backend API: http://localhost:8001")
        print("📚 Documentation API: http://localhost:8001/docs")
        print("\n✨ Fonctionnalités disponibles:")
        print("  🏠 Page d'accueil avec métriques")
        print("  📊 Analyse multimodale interactive")
        print("  🔬 Modélisation 3D prédictive")
        print("  ⛏️  Optimisation des forages")
        print("  📋 Rapports et analyses")
        print("\n🎯 Avantages de React vs Streamlit:")
        print("  • Interface moderne et responsive")
        print("  • Navigation fluide sans rechargement")
        print("  • Composants interactifs et animés")
        print("  • Performance optimisée")
        print("  • Déploiement facile")
        print("\n⏹️  Appuyez sur Ctrl+C pour arrêter")
        
        # Ouvrir le navigateur
        try:
            webbrowser.open('http://localhost:3000')
        except:
            pass
        
        # Attendre l'interruption
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Arrêt de l'application...")
            react_process.terminate()
            print("✅ Application arrêtée")
            
    except Exception as e:
        print(f"❌ Erreur lors du démarrage: {e}")

if __name__ == "__main__":
    main()
