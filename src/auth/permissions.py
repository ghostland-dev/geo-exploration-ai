"""
Gestionnaire de permissions pour l'application d'exploration géologique
"""

from typing import Dict, List, Optional, Any
from enum import Enum
import logging

logger = logging.getLogger(__name__)

class Permission(Enum):
    """Énumération des permissions disponibles"""
    
    # Permissions de lecture
    READ_SEISMIC = "read:seismic"
    READ_GEOPHYSICAL = "read:geophysical"
    READ_SATELLITE = "read:satellite"
    READ_TEXT = "read:text"
    READ_MODELING = "read:modeling"
    READ_DRILLING = "read:drilling"
    READ_REPORTS = "read:reports"
    READ_ALL = "read:all"
    
    # Permissions d'écriture
    WRITE_SEISMIC = "write:seismic"
    WRITE_GEOPHYSICAL = "write:geophysical"
    WRITE_SATELLITE = "write:satellite"
    WRITE_TEXT = "write:text"
    WRITE_MODELING = "write:modeling"
    WRITE_DRILLING = "write:drilling"
    WRITE_REPORTS = "write:reports"
    WRITE_ALL = "write:all"
    
    # Permissions de suppression
    DELETE_SEISMIC = "delete:seismic"
    DELETE_GEOPHYSICAL = "delete:geophysical"
    DELETE_SATELLITE = "delete:satellite"
    DELETE_TEXT = "delete:text"
    DELETE_MODELING = "delete:modeling"
    DELETE_DRILLING = "delete:drilling"
    DELETE_REPORTS = "delete:reports"
    DELETE_ALL = "delete:all"
    
    # Permissions d'administration
    MANAGE_USERS = "manage:users"
    MANAGE_SYSTEM = "manage:system"
    MANAGE_PERMISSIONS = "manage:permissions"
    MANAGE_SETTINGS = "manage:settings"

class Role(Enum):
    """Énumération des rôles utilisateur"""
    
    ADMIN = "admin"
    GEOLOGIST = "geologist"
    ENGINEER = "engineer"
    ANALYST = "analyst"
    VIEWER = "viewer"
    GUEST = "guest"

class PermissionManager:
    """
    Gestionnaire de permissions pour l'application
    """
    
    def __init__(self):
        """
        Initialise le gestionnaire de permissions
        """
        self.role_permissions = self._initialize_role_permissions()
        self.resource_permissions = self._initialize_resource_permissions()
    
    def _initialize_role_permissions(self) -> Dict[Role, List[Permission]]:
        """
        Initialise les permissions par rôle
        
        Returns:
            Dictionnaire des permissions par rôle
        """
        return {
            Role.ADMIN: [
                Permission.READ_ALL,
                Permission.WRITE_ALL,
                Permission.DELETE_ALL,
                Permission.MANAGE_USERS,
                Permission.MANAGE_SYSTEM,
                Permission.MANAGE_PERMISSIONS,
                Permission.MANAGE_SETTINGS
            ],
            Role.GEOLOGIST: [
                Permission.READ_SEISMIC,
                Permission.READ_GEOPHYSICAL,
                Permission.READ_SATELLITE,
                Permission.READ_TEXT,
                Permission.WRITE_SEISMIC,
                Permission.WRITE_GEOPHYSICAL,
                Permission.WRITE_SATELLITE,
                Permission.WRITE_TEXT,
                Permission.READ_MODELING,
                Permission.WRITE_MODELING,
                Permission.READ_DRILLING,
                Permission.READ_REPORTS,
                Permission.WRITE_REPORTS
            ],
            Role.ENGINEER: [
                Permission.READ_SEISMIC,
                Permission.READ_GEOPHYSICAL,
                Permission.READ_SATELLITE,
                Permission.READ_TEXT,
                Permission.READ_MODELING,
                Permission.WRITE_MODELING,
                Permission.READ_DRILLING,
                Permission.WRITE_DRILLING,
                Permission.READ_REPORTS,
                Permission.WRITE_REPORTS
            ],
            Role.ANALYST: [
                Permission.READ_SEISMIC,
                Permission.READ_GEOPHYSICAL,
                Permission.READ_SATELLITE,
                Permission.READ_TEXT,
                Permission.READ_MODELING,
                Permission.READ_DRILLING,
                Permission.READ_REPORTS,
                Permission.WRITE_REPORTS
            ],
            Role.VIEWER: [
                Permission.READ_REPORTS
            ],
            Role.GUEST: [
                # Aucune permission par défaut
            ]
        }
    
    def _initialize_resource_permissions(self) -> Dict[str, List[Permission]]:
        """
        Initialise les permissions par ressource
        
        Returns:
            Dictionnaire des permissions par ressource
        """
        return {
            "seismic": [
                Permission.READ_SEISMIC,
                Permission.WRITE_SEISMIC,
                Permission.DELETE_SEISMIC
            ],
            "geophysical": [
                Permission.READ_GEOPHYSICAL,
                Permission.WRITE_GEOPHYSICAL,
                Permission.DELETE_GEOPHYSICAL
            ],
            "satellite": [
                Permission.READ_SATELLITE,
                Permission.WRITE_SATELLITE,
                Permission.DELETE_SATELLITE
            ],
            "text": [
                Permission.READ_TEXT,
                Permission.WRITE_TEXT,
                Permission.DELETE_TEXT
            ],
            "modeling": [
                Permission.READ_MODELING,
                Permission.WRITE_MODELING
            ],
            "drilling": [
                Permission.READ_DRILLING,
                Permission.WRITE_DRILLING
            ],
            "reports": [
                Permission.READ_REPORTS,
                Permission.WRITE_REPORTS,
                Permission.DELETE_REPORTS
            ],
            "users": [
                Permission.MANAGE_USERS
            ],
            "system": [
                Permission.MANAGE_SYSTEM,
                Permission.MANAGE_PERMISSIONS,
                Permission.MANAGE_SETTINGS
            ]
        }
    
    def get_user_permissions(self, role: Role) -> List[Permission]:
        """
        Récupère les permissions d'un rôle
        
        Args:
            role: Rôle de l'utilisateur
            
        Returns:
            Liste des permissions
        """
        return self.role_permissions.get(role, [])
    
    def has_permission(self, role: Role, permission: Permission) -> bool:
        """
        Vérifie si un rôle a une permission spécifique
        
        Args:
            role: Rôle de l'utilisateur
            permission: Permission à vérifier
            
        Returns:
            True si le rôle a la permission
        """
        user_permissions = self.get_user_permissions(role)
        return permission in user_permissions
    
    def has_any_permission(self, role: Role, permissions: List[Permission]) -> bool:
        """
        Vérifie si un rôle a au moins une des permissions spécifiées
        
        Args:
            role: Rôle de l'utilisateur
            permissions: Liste des permissions à vérifier
            
        Returns:
            True si le rôle a au moins une permission
        """
        user_permissions = self.get_user_permissions(role)
        return any(permission in user_permissions for permission in permissions)
    
    def has_all_permissions(self, role: Role, permissions: List[Permission]) -> bool:
        """
        Vérifie si un rôle a toutes les permissions spécifiées
        
        Args:
            role: Rôle de l'utilisateur
            permissions: Liste des permissions à vérifier
            
        Returns:
            True si le rôle a toutes les permissions
        """
        user_permissions = self.get_user_permissions(role)
        return all(permission in user_permissions for permission in permissions)
    
    def can_access_resource(self, role: Role, resource: str, action: str = "read") -> bool:
        """
        Vérifie si un rôle peut accéder à une ressource
        
        Args:
            role: Rôle de l'utilisateur
            resource: Nom de la ressource
            action: Action à effectuer (read, write, delete)
            
        Returns:
            True si l'accès est autorisé
        """
        if resource not in self.resource_permissions:
            logger.warning(f"Ressource inconnue: {resource}")
            return False
        
        resource_permissions = self.resource_permissions[resource]
        user_permissions = self.get_user_permissions(role)
        
        # Vérifier les permissions spécifiques à la ressource
        for permission in resource_permissions:
            if permission.value.startswith(f"{action}:") and permission in user_permissions:
                return True
        
        # Vérifier les permissions globales
        if action == "read" and Permission.READ_ALL in user_permissions:
            return True
        elif action == "write" and Permission.WRITE_ALL in user_permissions:
            return True
        elif action == "delete" and Permission.DELETE_ALL in user_permissions:
            return True
        
        return False
    
    def get_accessible_resources(self, role: Role) -> List[str]:
        """
        Récupère la liste des ressources accessibles pour un rôle
        
        Args:
            role: Rôle de l'utilisateur
            
        Returns:
            Liste des ressources accessibles
        """
        accessible_resources = []
        user_permissions = self.get_user_permissions(role)
        
        for resource, permissions in self.resource_permissions.items():
            if any(permission in user_permissions for permission in permissions):
                accessible_resources.append(resource)
        
        return accessible_resources
    
    def add_permission_to_role(self, role: Role, permission: Permission) -> bool:
        """
        Ajoute une permission à un rôle
        
        Args:
            role: Rôle à modifier
            permission: Permission à ajouter
            
        Returns:
            True si la permission a été ajoutée
        """
        if role not in self.role_permissions:
            self.role_permissions[role] = []
        
        if permission not in self.role_permissions[role]:
            self.role_permissions[role].append(permission)
            logger.info(f"Permission {permission.value} ajoutée au rôle {role.value}")
            return True
        
        return False
    
    def remove_permission_from_role(self, role: Role, permission: Permission) -> bool:
        """
        Supprime une permission d'un rôle
        
        Args:
            role: Rôle à modifier
            permission: Permission à supprimer
            
        Returns:
            True si la permission a été supprimée
        """
        if role in self.role_permissions and permission in self.role_permissions[role]:
            self.role_permissions[role].remove(permission)
            logger.info(f"Permission {permission.value} supprimée du rôle {role.value}")
            return True
        
        return False
    
    def create_custom_role(self, role_name: str, permissions: List[Permission]) -> Role:
        """
        Crée un rôle personnalisé
        
        Args:
            role_name: Nom du rôle
            permissions: Liste des permissions
            
        Returns:
            Nouveau rôle créé
        """
        # Dans un vrai projet, vous devriez gérer cela différemment
        # car les énumérations sont immuables
        logger.warning("Création de rôles personnalisés non implémentée dans cette version")
        return Role.GUEST
    
    def get_permission_hierarchy(self) -> Dict[str, List[str]]:
        """
        Récupère la hiérarchie des permissions
        
        Returns:
            Hiérarchie des permissions
        """
        return {
            "admin": [
                "manage:users",
                "manage:system",
                "manage:permissions",
                "manage:settings",
                "read:all",
                "write:all",
                "delete:all"
            ],
            "geologist": [
                "read:seismic",
                "write:seismic",
                "read:geophysical",
                "write:geophysical",
                "read:satellite",
                "write:satellite",
                "read:text",
                "write:text",
                "read:modeling",
                "write:modeling",
                "read:drilling",
                "read:reports",
                "write:reports"
            ],
            "engineer": [
                "read:seismic",
                "read:geophysical",
                "read:satellite",
                "read:text",
                "read:modeling",
                "write:modeling",
                "read:drilling",
                "write:drilling",
                "read:reports",
                "write:reports"
            ],
            "analyst": [
                "read:seismic",
                "read:geophysical",
                "read:satellite",
                "read:text",
                "read:modeling",
                "read:drilling",
                "read:reports",
                "write:reports"
            ],
            "viewer": [
                "read:reports"
            ]
        }
    
    def validate_permission_string(self, permission_string: str) -> bool:
        """
        Valide une chaîne de permission
        
        Args:
            permission_string: Chaîne de permission à valider
            
        Returns:
            True si la permission est valide
        """
        try:
            permission = Permission(permission_string)
            return True
        except ValueError:
            return False
    
    def get_permission_description(self, permission: Permission) -> str:
        """
        Récupère la description d'une permission
        
        Args:
            permission: Permission à décrire
            
        Returns:
            Description de la permission
        """
        descriptions = {
            Permission.READ_SEISMIC: "Lire les données sismiques",
            Permission.WRITE_SEISMIC: "Modifier les données sismiques",
            Permission.DELETE_SEISMIC: "Supprimer les données sismiques",
            Permission.READ_GEOPHYSICAL: "Lire les données géophysiques",
            Permission.WRITE_GEOPHYSICAL: "Modifier les données géophysiques",
            Permission.DELETE_GEOPHYSICAL: "Supprimer les données géophysiques",
            Permission.READ_SATELLITE: "Lire les données satellitaires",
            Permission.WRITE_SATELLITE: "Modifier les données satellitaires",
            Permission.DELETE_SATELLITE: "Supprimer les données satellitaires",
            Permission.READ_TEXT: "Lire les données textuelles",
            Permission.WRITE_TEXT: "Modifier les données textuelles",
            Permission.DELETE_TEXT: "Supprimer les données textuelles",
            Permission.READ_MODELING: "Lire les modèles 3D",
            Permission.WRITE_MODELING: "Modifier les modèles 3D",
            Permission.READ_DRILLING: "Lire les données de forage",
            Permission.WRITE_DRILLING: "Modifier les données de forage",
            Permission.READ_REPORTS: "Lire les rapports",
            Permission.WRITE_REPORTS: "Modifier les rapports",
            Permission.DELETE_REPORTS: "Supprimer les rapports",
            Permission.MANAGE_USERS: "Gérer les utilisateurs",
            Permission.MANAGE_SYSTEM: "Gérer le système",
            Permission.MANAGE_PERMISSIONS: "Gérer les permissions",
            Permission.MANAGE_SETTINGS: "Gérer les paramètres"
        }
        
        return descriptions.get(permission, "Permission inconnue")
