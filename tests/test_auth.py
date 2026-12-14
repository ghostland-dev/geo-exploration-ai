"""
Tests d'authentification et de sécurité
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from src.auth.auth_manager import create_access_token, verify_password, hash_password
from src.auth.security import create_jwt_token, verify_jwt_token
from src.auth.permissions import check_permission, UserRole

class TestAuthManager:
    """Tests pour le gestionnaire d'authentification"""
    
    def test_create_access_token(self):
        """Test de création de token d'accès"""
        token = create_access_token("testuser", "viewer")
        assert token is not None
        assert isinstance(token, str)
        assert len(token) > 0
    
    def test_verify_password(self):
        """Test de vérification de mot de passe"""
        password = "testpassword123"
        hashed = hash_password(password)
        
        assert verify_password(password, hashed) is True
        assert verify_password("wrongpassword", hashed) is False
    
    def test_hash_password(self):
        """Test de hachage de mot de passe"""
        password = "testpassword123"
        hashed = hash_password(password)
        
        assert hashed is not None
        assert isinstance(hashed, str)
        assert hashed != password
        assert len(hashed) > 0
    
    def test_password_hashing_consistency(self):
        """Test de cohérence du hachage de mot de passe"""
        password = "testpassword123"
        hashed1 = hash_password(password)
        hashed2 = hash_password(password)
        
        # Les hachages doivent être différents (salt aléatoire)
        assert hashed1 != hashed2
        
        # Mais la vérification doit fonctionner pour les deux
        assert verify_password(password, hashed1) is True
        assert verify_password(password, hashed2) is True

class TestSecurity:
    """Tests pour les utilitaires de sécurité"""
    
    def test_create_jwt_token(self):
        """Test de création de token JWT"""
        token = create_jwt_token("testuser", "viewer")
        assert token is not None
        assert isinstance(token, str)
        assert len(token) > 0
    
    def test_verify_jwt_token(self):
        """Test de vérification de token JWT"""
        token = create_jwt_token("testuser", "viewer")
        payload = verify_jwt_token(token)
        
        assert payload is not None
        assert payload["sub"] == "testuser"
        assert payload["role"] == "viewer"
    
    def test_verify_invalid_jwt_token(self):
        """Test de vérification de token JWT invalide"""
        invalid_token = "invalid_token"
        payload = verify_jwt_token(invalid_token)
        
        assert payload is None
    
    def test_jwt_token_expiration(self):
        """Test d'expiration de token JWT"""
        # Créer un token avec une expiration très courte
        with patch('src.auth.security.timedelta') as mock_timedelta:
            mock_timedelta.return_value = 0  # Expiration immédiate
            token = create_jwt_token("testuser", "viewer")
        
        # Attendre un peu pour que le token expire
        import time
        time.sleep(1)
        
        payload = verify_jwt_token(token)
        assert payload is None

class TestPermissions:
    """Tests pour les permissions"""
    
    def test_check_permission_admin(self):
        """Test des permissions administrateur"""
        assert check_permission("admin", "create_user") is True
        assert check_permission("admin", "delete_user") is True
        assert check_permission("admin", "view_data") is True
        assert check_permission("admin", "edit_data") is True
    
    def test_check_permission_editor(self):
        """Test des permissions éditeur"""
        assert check_permission("editor", "create_user") is False
        assert check_permission("editor", "delete_user") is False
        assert check_permission("editor", "view_data") is True
        assert check_permission("editor", "edit_data") is True
    
    def test_check_permission_viewer(self):
        """Test des permissions visualiseur"""
        assert check_permission("viewer", "create_user") is False
        assert check_permission("viewer", "delete_user") is False
        assert check_permission("viewer", "view_data") is True
        assert check_permission("viewer", "edit_data") is False
    
    def test_check_permission_invalid_role(self):
        """Test des permissions avec un rôle invalide"""
        assert check_permission("invalid_role", "view_data") is False
        assert check_permission("invalid_role", "edit_data") is False
    
    def test_check_permission_invalid_action(self):
        """Test des permissions avec une action invalide"""
        assert check_permission("admin", "invalid_action") is False
        assert check_permission("editor", "invalid_action") is False
        assert check_permission("viewer", "invalid_action") is False

class TestAuthEndpoints:
    """Tests pour les endpoints d'authentification"""
    
    def test_login_success(self, test_client, test_user_data):
        """Test de connexion réussie"""
        # Créer un utilisateur de test
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # Se connecter
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = test_client.post("/api/auth/login", json=login_data)
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "token_type" in data
        assert data["token_type"] == "bearer"
    
    def test_login_invalid_credentials(self, test_client):
        """Test de connexion avec des identifiants invalides"""
        login_data = {
            "username": "nonexistent_user",
            "password": "wrongpassword"
        }
        response = test_client.post("/api/auth/login", json=login_data)
        
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_register_success(self, test_client, test_user_data):
        """Test d'inscription réussie"""
        response = test_client.post("/api/auth/register", json=test_user_data)
        
        assert response.status_code == 201
        data = response.json()
        assert "username" in data
        assert "email" in data
        assert "role" in data
        assert data["username"] == test_user_data["username"]
        assert data["email"] == test_user_data["email"]
    
    def test_register_duplicate_username(self, test_client, test_user_data):
        """Test d'inscription avec un nom d'utilisateur dupliqué"""
        # Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # Essayer de créer un autre utilisateur avec le même nom
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
    
    def test_register_duplicate_email(self, test_client, test_user_data):
        """Test d'inscription avec un email dupliqué"""
        # Créer un utilisateur
        response = test_client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        
        # Essayer de créer un autre utilisateur avec le même email
        duplicate_data = test_user_data.copy()
        duplicate_data["username"] = "different_username"
        response = test_client.post("/api/auth/register", json=duplicate_data)
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
    
    def test_register_invalid_email(self, test_client, test_user_data):
        """Test d'inscription avec un email invalide"""
        test_user_data["email"] = "invalid_email"
        response = test_client.post("/api/auth/register", json=test_user_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    def test_register_weak_password(self, test_client, test_user_data):
        """Test d'inscription avec un mot de passe faible"""
        test_user_data["password"] = "123"
        response = test_client.post("/api/auth/register", json=test_user_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    def test_get_current_user(self, test_client, test_user_data):
        """Test de récupération de l'utilisateur actuel"""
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
        
        # Récupérer l'utilisateur actuel
        response = test_client.get("/api/auth/me", headers=headers)
        assert response.status_code == 200
        
        data = response.json()
        assert data["username"] == test_user_data["username"]
        assert data["email"] == test_user_data["email"]
    
    def test_get_current_user_invalid_token(self, test_client):
        """Test de récupération de l'utilisateur actuel avec un token invalide"""
        headers = {"Authorization": "Bearer invalid_token"}
        response = test_client.get("/api/auth/me", headers=headers)
        
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_get_current_user_no_token(self, test_client):
        """Test de récupération de l'utilisateur actuel sans token"""
        response = test_client.get("/api/auth/me")
        
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_logout(self, test_client, test_user_data):
        """Test de déconnexion"""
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
        
        # Se déconnecter
        response = test_client.post("/api/auth/logout", headers=headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
    
    def test_refresh_token(self, test_client, test_user_data):
        """Test de rafraîchissement de token"""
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
        
        # Rafraîchir le token
        response = test_client.post("/api/auth/refresh", headers=headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "access_token" in data
        assert "token_type" in data
        assert data["token_type"] == "bearer"
    
    def test_change_password(self, test_client, test_user_data):
        """Test de changement de mot de passe"""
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
        
        # Changer le mot de passe
        new_password_data = {
            "current_password": test_user_data["password"],
            "new_password": "newpassword123"
        }
        response = test_client.post("/api/auth/change-password", json=new_password_data, headers=headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
    
    def test_change_password_wrong_current(self, test_client, test_user_data):
        """Test de changement de mot de passe avec un mot de passe actuel incorrect"""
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
        
        # Changer le mot de passe avec un mot de passe actuel incorrect
        new_password_data = {
            "current_password": "wrongpassword",
            "new_password": "newpassword123"
        }
        response = test_client.post("/api/auth/change-password", json=new_password_data, headers=headers)
        assert response.status_code == 400
        
        data = response.json()
        assert "detail" in data
    
    def test_change_password_weak_new(self, test_client, test_user_data):
        """Test de changement de mot de passe avec un nouveau mot de passe faible"""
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
        
        # Changer le mot de passe avec un nouveau mot de passe faible
        new_password_data = {
            "current_password": test_user_data["password"],
            "new_password": "123"
        }
        response = test_client.post("/api/auth/change-password", json=new_password_data, headers=headers)
        assert response.status_code == 422
        
        data = response.json()
        assert "detail" in data
