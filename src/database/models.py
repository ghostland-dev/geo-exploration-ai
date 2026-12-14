"""
Modèles de base de données pour l'application d'exploration géologique
"""

from datetime import datetime
from typing import Optional, Dict, Any, List
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, JSON, ForeignKey, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from pydantic import BaseModel, EmailStr
from enum import Enum

Base = declarative_base()

class UserRole(str, Enum):
    """Rôles utilisateur"""
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"

class ProjectStatus(str, Enum):
    """Statuts de projet"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    COMPLETED = "completed"
    ARCHIVED = "archived"

class DataType(str, Enum):
    """Types de données géologiques"""
    SEISMIC = "seismic"
    GEOPHYSICAL = "geophysical"
    SATELLITE = "satellite"
    TEXT = "text"
    MULTIMODAL = "multimodal"

class AnalysisStatus(str, Enum):
    """Statuts d'analyse"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

# Modèles SQLAlchemy

class User(Base):
    """Modèle utilisateur"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    role = Column(String(20), default=UserRole.VIEWER, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relations
    projects = relationship("Project", back_populates="owner")
    analyses = relationship("Analysis", back_populates="user")
    reports = relationship("Report", back_populates="user")

class Project(Base):
    """Modèle projet"""
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    status = Column(String(20), default=ProjectStatus.ACTIVE, nullable=False)
    created_by = Column(String(50), ForeignKey("users.username"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Métadonnées du projet
    location = Column(String(200))
    coordinates = Column(JSON)  # {"lat": 0.0, "lng": 0.0}
    area_km2 = Column(Float)
    depth_m = Column(Float)
    
    # Relations
    owner = relationship("User", back_populates="projects")
    datasets = relationship("Dataset", back_populates="project")
    analyses = relationship("Analysis", back_populates="project")
    reports = relationship("Report", back_populates="project")

class Dataset(Base):
    """Modèle dataset"""
    __tablename__ = "datasets"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    data_type = Column(String(20), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer)
    file_format = Column(String(20))
    
    # Métadonnées du dataset
    metadata = Column(JSON)
    coordinates = Column(JSON)
    dimensions = Column(JSON)  # {"width": 1000, "height": 1000, "depth": 100}
    resolution = Column(JSON)  # {"x": 1.0, "y": 1.0, "z": 1.0}
    
    # Relations
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    project = relationship("Project", back_populates="datasets")
    analyses = relationship("Analysis", back_populates="dataset")
    
    # Index
    __table_args__ = (
        Index('idx_dataset_type', 'data_type'),
        Index('idx_dataset_project', 'project_id'),
    )

class Analysis(Base):
    """Modèle analyse"""
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    analysis_type = Column(String(50), nullable=False)
    status = Column(String(20), default=AnalysisStatus.PENDING, nullable=False)
    
    # Paramètres d'analyse
    parameters = Column(JSON)
    results = Column(JSON)
    error_message = Column(Text)
    
    # Métadonnées
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relations
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    dataset_id = Column(Integer, ForeignKey("datasets.id"))
    
    user = relationship("User", back_populates="analyses")
    project = relationship("Project", back_populates="analyses")
    dataset = relationship("Dataset", back_populates="analyses")
    
    # Index
    __table_args__ = (
        Index('idx_analysis_status', 'status'),
        Index('idx_analysis_type', 'analysis_type'),
        Index('idx_analysis_user', 'user_id'),
    )

class Report(Base):
    """Modèle rapport"""
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    report_type = Column(String(50), nullable=False)
    
    # Contenu du rapport
    content = Column(JSON)
    file_path = Column(String(500))
    file_format = Column(String(20))
    
    # Métadonnées
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    
    user = relationship("User", back_populates="reports")
    project = relationship("Project", back_populates="reports")
    
    # Index
    __table_args__ = (
        Index('idx_report_type', 'report_type'),
        Index('idx_report_user', 'user_id'),
        Index('idx_report_project', 'project_id'),
    )

class Model3D(Base):
    """Modèle 3D"""
    __tablename__ = "models_3d"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    model_type = Column(String(50), nullable=False)
    
    # Données du modèle
    vertices = Column(JSON)
    faces = Column(JSON)
    properties = Column(JSON)
    
    # Métadonnées
    dimensions = Column(JSON)
    resolution = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relations
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    project = relationship("Project")
    
    # Index
    __table_args__ = (
        Index('idx_model_type', 'model_type'),
        Index('idx_model_project', 'project_id'),
    )

class DrillingLocation(Base):
    """Modèle emplacement de forage"""
    __tablename__ = "drilling_locations"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    coordinates = Column(JSON, nullable=False)  # {"lat": 0.0, "lng": 0.0, "depth": 0.0}
    
    # Propriétés géologiques
    geological_score = Column(Float)
    reservoir_properties = Column(JSON)
    mineral_potential = Column(Float)
    oil_potential = Column(Float)
    
    # Coûts et risques
    drilling_cost = Column(Float)
    risk_score = Column(Float)
    risk_factors = Column(JSON)
    
    # Métadonnées
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relations
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    project = relationship("Project")
    
    # Index
    __table_args__ = (
        Index('idx_drilling_project', 'project_id'),
        Index('idx_drilling_score', 'geological_score'),
    )

# Modèles Pydantic pour l'API

class UserBase(BaseModel):
    """Modèle de base utilisateur"""
    username: str
    email: EmailStr
    full_name: Optional[str] = None
    role: UserRole = UserRole.VIEWER
    is_active: bool = True

class UserCreate(UserBase):
    """Modèle de création utilisateur"""
    password: str

class UserUpdate(BaseModel):
    """Modèle de mise à jour utilisateur"""
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    """Modèle de réponse utilisateur"""
    id: int
    created_at: datetime
    updated_at: datetime
    last_login: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class ProjectBase(BaseModel):
    """Modèle de base projet"""
    name: str
    description: Optional[str] = None
    status: ProjectStatus = ProjectStatus.ACTIVE
    location: Optional[str] = None
    coordinates: Optional[Dict[str, float]] = None
    area_km2: Optional[float] = None
    depth_m: Optional[float] = None

class ProjectCreate(ProjectBase):
    """Modèle de création projet"""
    pass

class ProjectUpdate(BaseModel):
    """Modèle de mise à jour projet"""
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[ProjectStatus] = None
    location: Optional[str] = None
    coordinates: Optional[Dict[str, float]] = None
    area_km2: Optional[float] = None
    depth_m: Optional[float] = None

class ProjectResponse(ProjectBase):
    """Modèle de réponse projet"""
    id: int
    created_by: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class DatasetBase(BaseModel):
    """Modèle de base dataset"""
    name: str
    description: Optional[str] = None
    data_type: DataType
    file_path: str
    file_size: Optional[int] = None
    file_format: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    coordinates: Optional[Dict[str, float]] = None
    dimensions: Optional[Dict[str, int]] = None
    resolution: Optional[Dict[str, float]] = None

class DatasetCreate(DatasetBase):
    """Modèle de création dataset"""
    project_id: int

class DatasetUpdate(BaseModel):
    """Modèle de mise à jour dataset"""
    name: Optional[str] = None
    description: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    coordinates: Optional[Dict[str, float]] = None
    dimensions: Optional[Dict[str, int]] = None
    resolution: Optional[Dict[str, float]] = None

class DatasetResponse(DatasetBase):
    """Modèle de réponse dataset"""
    id: int
    project_id: int
    
    class Config:
        from_attributes = True

class AnalysisBase(BaseModel):
    """Modèle de base analyse"""
    name: str
    description: Optional[str] = None
    analysis_type: str
    parameters: Optional[Dict[str, Any]] = None

class AnalysisCreate(AnalysisBase):
    """Modèle de création analyse"""
    project_id: int
    dataset_id: Optional[int] = None

class AnalysisUpdate(BaseModel):
    """Modèle de mise à jour analyse"""
    name: Optional[str] = None
    description: Optional[str] = None
    parameters: Optional[Dict[str, Any]] = None

class AnalysisResponse(AnalysisBase):
    """Modèle de réponse analyse"""
    id: int
    status: AnalysisStatus
    results: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    user_id: int
    project_id: int
    dataset_id: Optional[int] = None
    
    class Config:
        from_attributes = True

class ReportBase(BaseModel):
    """Modèle de base rapport"""
    title: str
    description: Optional[str] = None
    report_type: str
    content: Optional[Dict[str, Any]] = None
    file_path: Optional[str] = None
    file_format: Optional[str] = None

class ReportCreate(ReportBase):
    """Modèle de création rapport"""
    project_id: int

class ReportUpdate(BaseModel):
    """Modèle de mise à jour rapport"""
    title: Optional[str] = None
    description: Optional[str] = None
    content: Optional[Dict[str, Any]] = None
    file_path: Optional[str] = None
    file_format: Optional[str] = None

class ReportResponse(ReportBase):
    """Modèle de réponse rapport"""
    id: int
    created_at: datetime
    updated_at: datetime
    user_id: int
    project_id: int
    
    class Config:
        from_attributes = True

class Model3DBase(BaseModel):
    """Modèle de base modèle 3D"""
    name: str
    description: Optional[str] = None
    model_type: str
    vertices: Optional[Dict[str, Any]] = None
    faces: Optional[Dict[str, Any]] = None
    properties: Optional[Dict[str, Any]] = None
    dimensions: Optional[Dict[str, float]] = None
    resolution: Optional[Dict[str, float]] = None

class Model3DCreate(Model3DBase):
    """Modèle de création modèle 3D"""
    project_id: int

class Model3DUpdate(BaseModel):
    """Modèle de mise à jour modèle 3D"""
    name: Optional[str] = None
    description: Optional[str] = None
    vertices: Optional[Dict[str, Any]] = None
    faces: Optional[Dict[str, Any]] = None
    properties: Optional[Dict[str, Any]] = None
    dimensions: Optional[Dict[str, float]] = None
    resolution: Optional[Dict[str, float]] = None

class Model3DResponse(Model3DBase):
    """Modèle de réponse modèle 3D"""
    id: int
    project_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class DrillingLocationBase(BaseModel):
    """Modèle de base emplacement de forage"""
    name: str
    coordinates: Dict[str, float]
    geological_score: Optional[float] = None
    reservoir_properties: Optional[Dict[str, Any]] = None
    mineral_potential: Optional[float] = None
    oil_potential: Optional[float] = None
    drilling_cost: Optional[float] = None
    risk_score: Optional[float] = None
    risk_factors: Optional[Dict[str, Any]] = None

class DrillingLocationCreate(DrillingLocationBase):
    """Modèle de création emplacement de forage"""
    project_id: int

class DrillingLocationUpdate(BaseModel):
    """Modèle de mise à jour emplacement de forage"""
    name: Optional[str] = None
    coordinates: Optional[Dict[str, float]] = None
    geological_score: Optional[float] = None
    reservoir_properties: Optional[Dict[str, Any]] = None
    mineral_potential: Optional[float] = None
    oil_potential: Optional[float] = None
    drilling_cost: Optional[float] = None
    risk_score: Optional[float] = None
    risk_factors: Optional[Dict[str, Any]] = None

class DrillingLocationResponse(DrillingLocationBase):
    """Modèle de réponse emplacement de forage"""
    id: int
    project_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
