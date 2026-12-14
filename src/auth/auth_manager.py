"""
Gestionnaire d'authentification pour l'application d'exploration géologique
"""

import jwt
import bcrypt
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from passlib.context import CryptContext
from fastapi import HTTPException, status
import logging

logger = logging.getLogger(__name__)

class AuthManager:
    """
    Gestionnaire d'authentification et d'autorisation
    """
    
    def __init__(self, secret_key: str, algorithm: str = "HS256", access_token_expire_minutes: int = 30):
        """
        Initialise le gestionnaire d'authentification
        
        Args:
            secret_key: Clé secrète pour JWT
            algorithm: Algorithme de signature JWT
            access_token_expire_minutes: Durée de validité du token d'accès
        """
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        
    def hash_password(self, password: str) -> str:
        """
        Hache un mot de passe
        
        Args:
            password: Mot de passe en clair
            
        Returns:
            Mot de passe haché
        """
        return self.pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        Vérifie un mot de passe
        
        Args:
            plain_password: Mot de passe en clair
            hashed_password: Mot de passe haché
            
        Returns:
            True si le mot de passe est correct
        """
        return self.pwd_context.verify(plain_password, hashed_password)
    
    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """
        Crée un token d'accès JWT
        
        Args:
            data: Données à inclure dans le token
            expires_delta: Durée de validité personnalisée
            
        Returns:
            Token JWT encodé
        """
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def verify_token(self, token: str) -> Dict[str, Any]:
        """
        Vérifie et décode un token JWT
        
        Args:
            token: Token JWT à vérifier
            
        Returns:
            Données décodées du token
            
        Raises:
            HTTPException: Si le token est invalide
        """
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token expiré",
                headers={"WWW-Authenticate": "Bearer"},
            )
        except jwt.JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token invalide",
                headers={"WWW-Authenticate": "Bearer"},
            )
    
    def create_user(self, username: str, email: str, password: str, role: str = "user") -> Dict[str, Any]:
        """
        Crée un nouvel utilisateur
        
        Args:
            username: Nom d'utilisateur
            email: Adresse email
            password: Mot de passe
            role: Rôle de l'utilisateur
            
        Returns:
            Informations de l'utilisateur créé
        """
        hashed_password = self.hash_password(password)
        
        user_data = {
            "username": username,
            "email": email,
            "hashed_password": hashed_password,
            "role": role,
            "created_at": datetime.utcnow().isoformat(),
            "is_active": True
        }
        
        # Ici, vous devriez sauvegarder l'utilisateur en base de données
        logger.info(f"Utilisateur créé: {username}")
        
        return user_data
    
    def authenticate_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Authentifie un utilisateur
        
        Args:
            username: Nom d'utilisateur
            password: Mot de passe
            
        Returns:
            Informations de l'utilisateur si authentifié, None sinon
        """
        # Ici, vous devriez récupérer l'utilisateur depuis la base de données
        # Pour l'exemple, nous utilisons des données simulées
        user = self._get_user_by_username(username)
        
        if not user:
            return None
        
        if not self.verify_password(password, user["hashed_password"]):
            return None
        
        if not user["is_active"]:
            return None
        
        return user
    
    def _get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Récupère un utilisateur par nom d'utilisateur
        
        Args:
            username: Nom d'utilisateur
            
        Returns:
            Informations de l'utilisateur ou None
        """
        # Simulation - dans un vrai projet, ceci viendrait de la base de données
        if username == "admin":
            return {
                "username": "admin",
                "email": "admin@example.com",
                "hashed_password": self.hash_password("admin123"),
                "role": "admin",
                "is_active": True
            }
        return None
    
    def create_admin_user(self) -> Dict[str, Any]:
        """
        Crée un utilisateur administrateur par défaut
        
        Returns:
            Informations de l'utilisateur administrateur
        """
        return self.create_user(
            username="admin",
            email="admin@example.com",
            password="admin123",
            role="admin"
        )
    
    def refresh_token(self, token: str) -> str:
        """
        Rafraîchit un token d'accès
        
        Args:
            token: Token actuel
            
        Returns:
            Nouveau token d'accès
        """
        payload = self.verify_token(token)
        username = payload.get("sub")
        
        if not username:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token invalide"
            )
        
        # Créer un nouveau token avec les mêmes données
        new_token_data = {
            "sub": username,
            "role": payload.get("role", "user"),
            "exp": datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        }
        
        return self.create_access_token(new_token_data)
    
    def get_user_permissions(self, user_role: str) -> list:
        """
        Récupère les permissions d'un rôle utilisateur
        
        Args:
            user_role: Rôle de l'utilisateur
            
        Returns:
            Liste des permissions
        """
        permissions = {
            "admin": [
                "read:all",
                "write:all",
                "delete:all",
                "manage:users",
                "manage:system"
            ],
            "geologist": [
                "read:seismic",
                "read:geophysical",
                "read:satellite",
                "write:analysis",
                "read:reports"
            ],
            "engineer": [
                "read:seismic",
                "read:geophysical",
                "write:modeling",
                "write:drilling",
                "read:reports"
            ],
            "user": [
                "read:reports",
                "read:public_data"
            ]
        }
        
        return permissions.get(user_role, permissions["user"])
    
    def check_permission(self, user_role: str, required_permission: str) -> bool:
        """
        Vérifie si un utilisateur a une permission spécifique
        
        Args:
            user_role: Rôle de l'utilisateur
            required_permission: Permission requise
            
        Returns:
            True si l'utilisateur a la permission
        """
        user_permissions = self.get_user_permissions(user_role)
        return required_permission in user_permissions
