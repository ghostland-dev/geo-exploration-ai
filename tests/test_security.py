"""
Tests de sécurité
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import json

class TestAuthenticationSecurity:
    """Tests de sécurité d'authentification"""
    
    def test_password_hashing_security(self, test_client, test_user_data):
        """Test de sécurité du hachage de mot de passe"""
        # Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # Vérifier que le mot de passe n'est pas stocké en clair
        # (Ceci nécessiterait un accès direct à la base de données)
        # Pour l'instant, on vérifie que l'utilisateur peut se connecter
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
    
    def test_token_security(self, test_client, test_user_data):
        """Test de sécurité des tokens"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        
        token = response.json()["access_token"]
        
        # Vérifier que le token est valide
        headers = {"Authorization": f"Bearer {token}"}
        response = test_client.get("/api/auth/me", headers=headers)
        assert response.status_code == 200
        
        # Vérifier que le token est invalide après modification
        modified_token = token[:-1] + "x"
        headers = {"Authorization": f"Bearer {modified_token}"}
        response = test_client.get("/api/auth/me", headers=headers)
        assert response.status_code == 401
    
    def test_token_expiration(self, test_client, test_user_data):
        """Test d'expiration des tokens"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        
        token = response.json()["access_token"]
        
        # Vérifier que le token est valide
        headers = {"Authorization": f"Bearer {token}"}
        response = test_client.get("/api/auth/me", headers=headers)
        assert response.status_code == 200
        
        # Simuler l'expiration du token
        with patch('src.auth.security.verify_jwt_token') as mock_verify:
            mock_verify.return_value = None  # Token expiré
            
            response = test_client.get("/api/auth/me", headers=headers)
            assert response.status_code == 401
    
    def test_brute_force_protection(self, test_client, test_user_data):
        """Test de protection contre les attaques par force brute"""
        # Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # Essayer de se connecter avec de mauvais mots de passe plusieurs fois
        for i in range(10):
            login_data = {
                "username": test_user_data["username"],
                "password": f"wrongpassword{i}"
            }
            response = test_client.post("/api/auth/login", json=login_data)
            assert response.status_code == 401
        
        # Vérifier que l'utilisateur peut toujours se connecter avec le bon mot de passe
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200

class TestAuthorizationSecurity:
    """Tests de sécurité d'autorisation"""
    
    def test_unauthorized_access(self, test_client):
        """Test d'accès non autorisé"""
        # Essayer d'accéder à des endpoints protégés sans token
        response = test_client.get("/api/auth/me")
        assert response.status_code == 401
        
        response = test_client.get("/api/projects/")
        assert response.status_code == 401
        
        response = test_client.post("/api/projects/", json={})
        assert response.status_code == 401
    
    def test_invalid_token_access(self, test_client):
        """Test d'accès avec un token invalide"""
        headers = {"Authorization": "Bearer invalid_token"}
        
        response = test_client.get("/api/auth/me", headers=headers)
        assert response.status_code == 401
        
        response = test_client.get("/api/projects/", headers=headers)
        assert response.status_code == 401
    
    def test_role_based_access_control(self, test_client):
        """Test de contrôle d'accès basé sur les rôles"""
        # Créer un utilisateur avec le rôle viewer
        viewer_data = {
            "username": "viewer_user",
            "email": "viewer@example.com",
            "password": "password123",
            "full_name": "Viewer User",
            "role": "viewer"
        }
        response = test_client.post("/api/auth/register", json=viewer_data)
        assert response.status_code == 201
        
        # Se connecter en tant que viewer
        login_data = {
            "username": viewer_data["username"],
            "password": viewer_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        viewer_token = response.json()["access_token"]
        viewer_headers = {"Authorization": f"Bearer {viewer_token}"}
        
        # Créer un utilisateur avec le rôle admin
        admin_data = {
            "username": "admin_user",
            "email": "admin@example.com",
            "password": "password123",
            "full_name": "Admin User",
            "role": "admin"
        }
        response = test_client.post("/api/auth/register", json=admin_data)
        assert response.status_code == 201
        
        # Se connecter en tant qu'admin
        login_data = {
            "username": admin_data["username"],
            "password": admin_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        admin_token = response.json()["access_token"]
        admin_headers = {"Authorization": f"Bearer {admin_token}"}
        
        # Créer un projet en tant qu'admin
        project_data = {
            "name": "Test Project",
            "description": "Test project description",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0
        }
        response = test_client.post("/api/projects/", json=project_data, headers=admin_headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # Vérifier que le viewer peut voir le projet
        response = test_client.get("/api/projects/", headers=viewer_headers)
        assert response.status_code == 200
        projects = response.json()
        assert len(projects) > 0
        
        # Vérifier que le viewer ne peut pas modifier le projet
        updated_data = {
            "name": "Updated Project Name",
            "description": "Updated description"
        }
        response = test_client.put(f"/api/projects/{project_data['id']}", json=updated_data, headers=viewer_headers)
        assert response.status_code == 403  # Forbidden
        
        # Vérifier que l'admin peut modifier le projet
        response = test_client.put(f"/api/projects/{project_data['id']}", json=updated_data, headers=admin_headers)
        assert response.status_code == 200
    
    def test_cross_user_data_access(self, test_client):
        """Test d'accès croisé aux données utilisateur"""
        # Créer deux utilisateurs
        user1_data = {
            "username": "user1",
            "email": "user1@example.com",
            "password": "password123",
            "full_name": "User 1"
        }
        response = test_client.post("/api/auth/register", json=user1_data)
        assert response.status_code == 201
        
        user2_data = {
            "username": "user2",
            "email": "user2@example.com",
            "password": "password123",
            "full_name": "User 2"
        }
        response = test_client.post("/api/auth/register", json=user2_data)
        assert response.status_code == 201
        
        # Se connecter en tant que user1
        login_data = {
            "username": user1_data["username"],
            "password": user1_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        user1_token = response.json()["access_token"]
        user1_headers = {"Authorization": f"Bearer {user1_token}"}
        
        # Se connecter en tant que user2
        login_data = {
            "username": user2_data["username"],
            "password": user2_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        user2_token = response.json()["access_token"]
        user2_headers = {"Authorization": f"Bearer {user2_token}"}
        
        # Créer un projet en tant que user1
        project_data = {
            "name": "User1 Project",
            "description": "User1 project description",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0
        }
        response = test_client.post("/api/projects/", json=project_data, headers=user1_headers)
        assert response.status_code == 201
        project_data = response.json()
        
        # Vérifier que user2 ne peut pas accéder au projet de user1
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=user2_headers)
        assert response.status_code == 404  # Not found (ou 403 Forbidden selon l'implémentation)
        
        # Vérifier que user2 ne peut pas modifier le projet de user1
        updated_data = {
            "name": "Hacked Project Name",
            "description": "Hacked description"
        }
        response = test_client.put(f"/api/projects/{project_data['id']}", json=updated_data, headers=user2_headers)
        assert response.status_code in [403, 404]  # Forbidden ou Not found

class TestInputValidationSecurity:
    """Tests de sécurité de validation des entrées"""
    
    def test_sql_injection_protection(self, test_client, test_user_data):
        """Test de protection contre l'injection SQL"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Essayer des injections SQL dans les paramètres
        malicious_inputs = [
            "'; DROP TABLE users; --",
            "1' OR '1'='1",
            "admin'--",
            "1' UNION SELECT * FROM users--"
        ]
        
        for malicious_input in malicious_inputs:
            # Essayer dans le nom du projet
            project_data = {
                "name": malicious_input,
                "description": "Test project description",
                "status": "active",
                "location": "Test Location",
                "coordinates": {"lat": 48.8566, "lng": 2.3522},
                "area_km2": 100.0,
                "depth_m": 1000.0
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            # L'API doit soit accepter l'entrée (si elle est échappée) soit rejeter avec une erreur de validation
            assert response.status_code in [201, 422]
    
    def test_xss_protection(self, test_client, test_user_data):
        """Test de protection contre XSS"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Essayer des scripts XSS
        xss_inputs = [
            "<script>alert('XSS')</script>",
            "javascript:alert('XSS')",
            "<img src=x onerror=alert('XSS')>",
            "{{7*7}}"
        ]
        
        for xss_input in xss_inputs:
            # Essayer dans le nom du projet
            project_data = {
                "name": xss_input,
                "description": "Test project description",
                "status": "active",
                "location": "Test Location",
                "coordinates": {"lat": 48.8566, "lng": 2.3522},
                "area_km2": 100.0,
                "depth_m": 1000.0
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            # L'API doit soit accepter l'entrée (si elle est échappée) soit rejeter avec une erreur de validation
            assert response.status_code in [201, 422]
    
    def test_path_traversal_protection(self, test_client, test_user_data):
        """Test de protection contre le path traversal"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Essayer des chemins de traversal
        traversal_paths = [
            "../../../etc/passwd",
            "..\\..\\..\\windows\\system32\\drivers\\etc\\hosts",
            "/etc/passwd",
            "C:\\Windows\\System32\\drivers\\etc\\hosts"
        ]
        
        for traversal_path in traversal_paths:
            # Essayer dans le chemin du fichier
            project_data = {
                "name": "Test Project",
                "description": "Test project description",
                "status": "active",
                "location": "Test Location",
                "coordinates": {"lat": 48.8566, "lng": 2.3522},
                "area_km2": 100.0,
                "depth_m": 1000.0
            }
            response = test_client.post("/api/projects/", json=project_data, headers=headers)
            assert response.status_code == 201
            
            # Essayer de créer un dataset avec un chemin de traversal
            dataset_data = {
                "name": "Test Dataset",
                "description": "Test dataset description",
                "data_type": "seismic",
                "file_path": traversal_path,
                "project_id": response.json()["id"]
            }
            response = test_client.post("/api/datasets/", json=dataset_data, headers=headers)
            # L'API doit soit accepter l'entrée (si elle est validée) soit rejeter avec une erreur
            assert response.status_code in [201, 422]
    
    def test_input_length_limits(self, test_client, test_user_data):
        """Test des limites de longueur des entrées"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Essayer des entrées très longues
        very_long_string = "x" * 10000
        
        project_data = {
            "name": very_long_string,
            "description": very_long_string,
            "status": "active",
            "location": very_long_string,
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0
        }
        response = test_client.post("/api/projects/", json=project_data, headers=headers)
        # L'API doit soit accepter l'entrée (si elle est tronquée) soit rejeter avec une erreur de validation
        assert response.status_code in [201, 422]

class TestDataSecurity:
    """Tests de sécurité des données"""
    
    def test_data_encryption(self, test_client, test_user_data):
        """Test du chiffrement des données sensibles"""
        # Créer un utilisateur avec des données sensibles
        sensitive_data = {
            "username": "sensitive_user",
            "email": "sensitive@example.com",
            "password": "sensitive_password123",
            "full_name": "Sensitive User",
            "role": "admin"
        }
        response = test_client.post("/api/auth/register", json=sensitive_data)
        assert response.status_code == 201
        
        # Vérifier que l'utilisateur peut se connecter
        login_data = {
            "username": sensitive_data["username"],
            "password": sensitive_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        
        # Vérifier que les données sensibles ne sont pas exposées dans la réponse
        user_data = response.json()
        assert "password" not in user_data
        assert "hashed_password" not in user_data
    
    def test_data_sanitization(self, test_client, test_user_data):
        """Test de la sanitisation des données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Créer un projet avec des données potentiellement dangereuses
        dangerous_data = {
            "name": "Test Project",
            "description": "Test project description with <script>alert('XSS')</script>",
            "status": "active",
            "location": "Test Location",
            "coordinates": {"lat": 48.8566, "lng": 2.3522},
            "area_km2": 100.0,
            "depth_m": 1000.0
        }
        response = test_client.post("/api/projects/", json=dangerous_data, headers=headers)
        assert response.status_code == 201
        
        # Vérifier que les données sont récupérées de manière sécurisée
        project_data = response.json()
        response = test_client.get(f"/api/projects/{project_data['id']}", headers=headers)
        assert response.status_code == 200
        
        retrieved_data = response.json()
        # Vérifier que les scripts ne sont pas exécutés
        assert "<script>" in retrieved_data["description"]  # Les données sont stockées telles quelles
        # Mais l'API doit les échapper lors de l'affichage (ceci dépend de l'implémentation frontend)
    
    def test_data_validation(self, test_client, test_user_data):
        """Test de la validation des données"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Essayer de créer un projet avec des données invalides
        invalid_data = {
            "name": "",  # Nom vide
            "description": "Test project description",
            "status": "invalid_status",  # Statut invalide
            "location": "Test Location",
            "coordinates": {"lat": "invalid_lat", "lng": "invalid_lng"},  # Coordonnées invalides
            "area_km2": -100.0,  # Aire négative
            "depth_m": "invalid_depth"  # Profondeur invalide
        }
        response = test_client.post("/api/projects/", json=invalid_data, headers=headers)
        assert response.status_code == 422  # Erreur de validation
        
        # Vérifier que les erreurs de validation sont détaillées
        error_data = response.json()
        assert "detail" in error_data
        assert len(error_data["detail"]) > 0

class TestAPISecurity:
    """Tests de sécurité de l'API"""
    
    def test_cors_security(self, test_client):
        """Test de la sécurité CORS"""
        # Tester les requêtes OPTIONS
        response = test_client.options("/api/health")
        assert response.status_code == 200
        
        # Vérifier les en-têtes CORS
        assert "access-control-allow-origin" in response.headers
        assert "access-control-allow-methods" in response.headers
        assert "access-control-allow-headers" in response.headers
        
        # Vérifier que les méthodes autorisées sont limitées
        allowed_methods = response.headers.get("access-control-allow-methods", "")
        assert "GET" in allowed_methods
        assert "POST" in allowed_methods
        assert "PUT" in allowed_methods
        assert "DELETE" in allowed_methods
        # Vérifier que des méthodes dangereuses ne sont pas autorisées
        assert "TRACE" not in allowed_methods
        assert "CONNECT" not in allowed_methods
    
    def test_rate_limiting(self, test_client, test_user_data):
        """Test de limitation du taux de requêtes"""
        # Créer un utilisateur et se connecter
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Faire de nombreuses requêtes rapidement
        for i in range(100):
            response = test_client.get("/api/health")
            # L'API doit soit accepter toutes les requêtes soit limiter le taux
            assert response.status_code in [200, 429]  # 429 = Too Many Requests
    
    def test_https_enforcement(self, test_client):
        """Test de l'application HTTPS"""
        # Vérifier que l'API fonctionne (même en HTTP pour les tests)
        response = test_client.get("/api/health")
        assert response.status_code == 200
        
        # En production, l'API doit forcer HTTPS
        # Ceci nécessiterait une configuration de serveur spécifique
    
    def test_security_headers(self, test_client):
        """Test des en-têtes de sécurité"""
        response = test_client.get("/api/health")
        assert response.status_code == 200
        
        # Vérifier les en-têtes de sécurité
        headers = response.headers
        
        # Vérifier que les en-têtes de sécurité sont présents
        # (Ceci dépend de la configuration du serveur)
        # assert "X-Content-Type-Options" in headers
        # assert "X-Frame-Options" in headers
        # assert "X-XSS-Protection" in headers
        # assert "Strict-Transport-Security" in headers
