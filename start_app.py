#!/usr/bin/env python3
"""
Script de démarrage pour l'application React d'exploration géologique
Lance le backend FastAPI et l'application React
"""

import subprocess
import sys
import os
import time
import webbrowser
from pathlib import Path

def check_dependencies():
    """Vérifie que toutes les dépendances sont installées"""
    print("🔍 Vérification des dépendances...")
    
    # Vérifier Python
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ requis")
        return False
    
    # Vérifier Node.js
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode != 0:
            print("❌ Node.js non installé")
            return False
        print(f"✅ Node.js {result.stdout.strip()}")
    except FileNotFoundError:
        print("❌ Node.js non trouvé")
        return False
    
    # Vérifier npm
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        if result.returncode != 0:
            print("❌ npm non installé")
            return False
        print(f"✅ npm {result.stdout.strip()}")
    except FileNotFoundError:
        print("❌ npm non trouvé")
        return False
    
    return True

def install_frontend_dependencies():
    """Installe les dépendances frontend"""
    print("📦 Installation des dépendances frontend...")
    
    frontend_dir = Path(__file__).parent / "frontend"
    if not frontend_dir.exists():
        print("❌ Dossier frontend non trouvé")
        return False
    
    try:
        result = subprocess.run(
            ['npm', 'install'],
            cwd=frontend_dir,
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print(f"❌ Erreur lors de l'installation: {result.stderr}")
            return False
        print("✅ Dépendances frontend installées")
        return True
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False

def start_backend():
    """Démarre le backend FastAPI"""
    print("🚀 Démarrage du backend FastAPI...")
    
    backend_dir = Path(__file__).parent / "backend"
    if not backend_dir.exists():
        print("❌ Dossier backend non trouvé")
        return None
    
    try:
        # Activer l'environnement virtuel et démarrer le backend
        if os.name == 'nt':  # Windows
            activate_script = Path(__file__).parent / "venv" / "Scripts" / "activate.bat"
            cmd = f'"{activate_script}" && cd backend && python main.py'
        else:  # Linux/Mac
            activate_script = Path(__file__).parent / "venv" / "bin" / "activate"
            cmd = f'source "{activate_script}" && cd backend && python main.py'
        
        process = subprocess.Popen(
            cmd,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Attendre un peu pour que le serveur démarre
        time.sleep(3)
        
        # Vérifier si le processus est toujours en cours
        if process.poll() is None:
            print("✅ Backend démarré sur http://localhost:8000")
            return process
        else:
            print("❌ Erreur lors du démarrage du backend")
            return None
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return None

def start_frontend():
    """Démarre l'application React"""
    print("🚀 Démarrage de l'application React...")
    
    frontend_dir = Path(__file__).parent / "frontend"
    if not frontend_dir.exists():
        print("❌ Dossier frontend non trouvé")
        return None
    
    try:
        process = subprocess.Popen(
            ['npm', 'start'],
            cwd=frontend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Attendre un peu pour que l'application démarre
        time.sleep(5)
        
        # Vérifier si le processus est toujours en cours
        if process.poll() is None:
            print("✅ Application React démarrée sur http://localhost:3000")
            return process
        else:
            print("❌ Erreur lors du démarrage de l'application React")
            return None
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return None

def main():
    """Fonction principale"""
    print("🌍 Démarrage de l'Application d'Exploration Géologique")
    print("=" * 60)
    
    # Vérifier les dépendances
    if not check_dependencies():
        print("❌ Dépendances manquantes. Veuillez les installer.")
        return
    
    # Installer les dépendances frontend
    if not install_frontend_dependencies():
        print("❌ Impossible d'installer les dépendances frontend")
        return
    
    # Démarrer le backend
    backend_process = start_backend()
    if not backend_process:
        print("❌ Impossible de démarrer le backend")
        return
    
    # Démarrer le frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print("❌ Impossible de démarrer le frontend")
        if backend_process:
            backend_process.terminate()
        return
    
    print("\n🎉 Application démarrée avec succès!")
    print("📱 Frontend: http://localhost:3000")
    print("🔧 Backend API: http://localhost:8000")
    print("📚 Documentation API: http://localhost:8000/docs")
    print("\n⏹️  Appuyez sur Ctrl+C pour arrêter l'application")
    
    # Ouvrir le navigateur
    try:
        webbrowser.open('http://localhost:3000')
    except:
        pass
    
    try:
        # Attendre que l'utilisateur arrête l'application
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Arrêt de l'application...")
        
        # Arrêter les processus
        if frontend_process:
            frontend_process.terminate()
        if backend_process:
            backend_process.terminate()
        
        print("✅ Application arrêtée")

if __name__ == "__main__":
    main()
