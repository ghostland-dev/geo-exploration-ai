"""
Gestionnaire de sécurité pour l'application d'exploration géologique
"""

import hashlib
import secrets
import logging
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import re

logger = logging.getLogger(__name__)

class SecurityManager:
    """
    Gestionnaire de sécurité pour l'application
    """
    
    def __init__(self):
        """
        Initialise le gestionnaire de sécurité
        """
        self.password_min_length = 8
        self.password_require_uppercase = True
        self.password_require_lowercase = True
        self.password_require_numbers = True
        self.password_require_special = True
        self.max_login_attempts = 5
        self.lockout_duration = 30  # minutes
        
    def validate_password_strength(self, password: str) -> Dict[str, Any]:
        """
        Valide la force d'un mot de passe
        
        Args:
            password: Mot de passe à valider
            
        Returns:
            Dictionnaire avec le résultat de la validation
        """
        errors = []
        score = 0
        
        # Longueur minimale
        if len(password) < self.password_min_length:
            errors.append(f"Le mot de passe doit contenir au moins {self.password_min_length} caractères")
        else:
            score += 1
        
        # Majuscules
        if self.password_require_uppercase and not re.search(r'[A-Z]', password):
            errors.append("Le mot de passe doit contenir au moins une majuscule")
        else:
            score += 1
        
        # Minuscules
        if self.password_require_lowercase and not re.search(r'[a-z]', password):
            errors.append("Le mot de passe doit contenir au moins une minuscule")
        else:
            score += 1
        
        # Chiffres
        if self.password_require_numbers and not re.search(r'\d', password):
            errors.append("Le mot de passe doit contenir au moins un chiffre")
        else:
            score += 1
        
        # Caractères spéciaux
        if self.password_require_special and not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            errors.append("Le mot de passe doit contenir au moins un caractère spécial")
        else:
            score += 1
        
        # Mots de passe communs
        common_passwords = [
            "password", "123456", "123456789", "qwerty", "abc123",
            "password123", "admin", "letmein", "welcome", "monkey"
        ]
        
        if password.lower() in common_passwords:
            errors.append("Ce mot de passe est trop commun")
            score -= 2
        
        # Score de force
        strength_levels = {
            0: "Très faible",
            1: "Faible",
            2: "Moyen",
            3: "Bon",
            4: "Très bon",
            5: "Excellent"
        }
        
        strength = strength_levels.get(min(score, 5), "Très faible")
        
        return {
            "is_valid": len(errors) == 0,
            "errors": errors,
            "score": score,
            "strength": strength
        }
    
    def generate_secure_token(self, length: int = 32) -> str:
        """
        Génère un token sécurisé
        
        Args:
            length: Longueur du token
            
        Returns:
            Token sécurisé
        """
        return secrets.token_urlsafe(length)
    
    def generate_api_key(self) -> str:
        """
        Génère une clé API sécurisée
        
        Returns:
            Clé API
        """
        return f"geo_api_{secrets.token_urlsafe(32)}"
    
    def hash_sensitive_data(self, data: str) -> str:
        """
        Hache des données sensibles
        
        Args:
            data: Données à hacher
            
        Returns:
            Données hachées
        """
        return hashlib.sha256(data.encode()).hexdigest()
    
    def validate_email(self, email: str) -> bool:
        """
        Valide une adresse email
        
        Args:
            email: Adresse email à valider
            
        Returns:
            True si l'email est valide
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def sanitize_input(self, input_string: str) -> str:
        """
        Nettoie une chaîne d'entrée pour éviter les injections
        
        Args:
            input_string: Chaîne à nettoyer
            
        Returns:
            Chaîne nettoyée
        """
        # Supprimer les caractères dangereux
        dangerous_chars = ['<', '>', '"', "'", '&', ';', '(', ')', '|', '`']
        for char in dangerous_chars:
            input_string = input_string.replace(char, '')
        
        # Limiter la longueur
        input_string = input_string[:1000]
        
        return input_string.strip()
    
    def check_rate_limit(self, identifier: str, action: str, limit: int = 10, window: int = 60) -> bool:
        """
        Vérifie si une action respecte la limite de taux
        
        Args:
            identifier: Identifiant unique (IP, utilisateur, etc.)
            action: Action effectuée
            limit: Limite d'actions par fenêtre
            window: Fenêtre de temps en secondes
            
        Returns:
            True si l'action est autorisée
        """
        # Dans un vrai projet, ceci utiliserait Redis ou une base de données
        # Pour l'exemple, nous simulons une vérification simple
        current_time = datetime.utcnow()
        
        # Simulation - dans la réalité, vous vérifieriez les logs d'activité
        return True
    
    def log_security_event(self, event_type: str, user_id: Optional[str], 
                          details: Dict[str, Any], severity: str = "INFO"):
        """
        Enregistre un événement de sécurité
        
        Args:
            event_type: Type d'événement
            user_id: ID de l'utilisateur (optionnel)
            details: Détails de l'événement
            severity: Niveau de gravité
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": event_type,
            "user_id": user_id,
            "details": details,
            "severity": severity
        }
        
        if severity == "ERROR":
            logger.error(f"Security event: {log_entry}")
        elif severity == "WARNING":
            logger.warning(f"Security event: {log_entry}")
        else:
            logger.info(f"Security event: {log_entry}")
    
    def validate_file_upload(self, filename: str, file_size: int, 
                           allowed_extensions: list, max_size: int = 10 * 1024 * 1024) -> Dict[str, Any]:
        """
        Valide un fichier uploadé
        
        Args:
            filename: Nom du fichier
            file_size: Taille du fichier en octets
            allowed_extensions: Extensions autorisées
            max_size: Taille maximale en octets
            
        Returns:
            Résultat de la validation
        """
        errors = []
        
        # Vérifier l'extension
        file_extension = filename.split('.')[-1].lower() if '.' in filename else ''
        if file_extension not in allowed_extensions:
            errors.append(f"Extension de fichier non autorisée. Extensions autorisées: {', '.join(allowed_extensions)}")
        
        # Vérifier la taille
        if file_size > max_size:
            errors.append(f"Fichier trop volumineux. Taille maximale: {max_size / (1024*1024):.1f} MB")
        
        # Vérifier le nom du fichier
        if not re.match(r'^[a-zA-Z0-9._-]+$', filename):
            errors.append("Nom de fichier invalide. Utilisez uniquement des lettres, chiffres, points, tirets et underscores")
        
        return {
            "is_valid": len(errors) == 0,
            "errors": errors
        }
    
    def generate_csrf_token(self) -> str:
        """
        Génère un token CSRF
        
        Returns:
            Token CSRF
        """
        return secrets.token_urlsafe(32)
    
    def verify_csrf_token(self, token: str, session_token: str) -> bool:
        """
        Vérifie un token CSRF
        
        Args:
            token: Token fourni
            session_token: Token de session
            
        Returns:
            True si le token est valide
        """
        return token == session_token
    
    def encrypt_sensitive_data(self, data: str, key: str) -> str:
        """
        Chiffre des données sensibles
        
        Args:
            data: Données à chiffrer
            key: Clé de chiffrement
            
        Returns:
            Données chiffrées (base64)
        """
        import base64
        from cryptography.fernet import Fernet
        
        # Générer une clé à partir du mot de passe
        key_hash = hashlib.sha256(key.encode()).digest()
        fernet = Fernet(base64.urlsafe_b64encode(key_hash))
        
        encrypted_data = fernet.encrypt(data.encode())
        return base64.urlsafe_b64encode(encrypted_data).decode()
    
    def decrypt_sensitive_data(self, encrypted_data: str, key: str) -> str:
        """
        Déchiffre des données sensibles
        
        Args:
            encrypted_data: Données chiffrées
            key: Clé de déchiffrement
            
        Returns:
            Données déchiffrées
        """
        import base64
        from cryptography.fernet import Fernet
        
        # Générer une clé à partir du mot de passe
        key_hash = hashlib.sha256(key.encode()).digest()
        fernet = Fernet(base64.urlsafe_b64encode(key_hash))
        
        decrypted_data = fernet.decrypt(base64.urlsafe_b64decode(encrypted_data))
        return decrypted_data.decode()
