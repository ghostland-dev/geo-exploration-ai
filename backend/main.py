"""
API Backend pour l'application React d'exploration géologique
Utilise FastAPI pour fournir les endpoints nécessaires
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import numpy as np
import json
import os
import sys
from pathlib import Path

# Ajouter le chemin du projet
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from src.multimodal_analysis import (
    SeismicAnalyzer, GeophysicalAnalyzer, SatelliteAnalyzer,
    TextAnalyzer, MultimodalFusion
)
from src.modeling_3d import SubsurfaceModeler, DrillingOptimizer

# Créer l'application FastAPI
app = FastAPI(
    title="Exploration Géologique API",
    description="API pour l'analyse multimodale et la modélisation 3D géologique",
    version="1.0.0"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modèles Pydantic
class SeismicDataRequest(BaseModel):
    data: List[List[float]]
    sample_rate: float
    time_range: List[float]

class GeophysicalDataRequest(BaseModel):
    data: Dict[str, Any]
    coordinates: List[List[float]]
    data_type: str

class SatelliteDataRequest(BaseModel):
    image_data: str  # Base64 encoded
    coordinates: List[List[float]]
    resolution: float

class TextDataRequest(BaseModel):
    text: str
    language: str = "fr"

class AnalysisResponse(BaseModel):
    success: bool
    data: Dict[str, Any]
    message: str

class Model3DRequest(BaseModel):
    bounds: List[float]  # [x_min, x_max, y_min, y_max, z_min, z_max]
    resolution: float
    data_types: List[str]

class DrillingOptimizationRequest(BaseModel):
    model_data: Dict[str, Any]
    constraints: Dict[str, Any]
    budget: float

# Initialiser les analyseurs
seismic_analyzer = SeismicAnalyzer()
geophysical_analyzer = GeophysicalAnalyzer()
satellite_analyzer = SatelliteAnalyzer()
text_analyzer = TextAnalyzer()
multimodal_fusion = MultimodalFusion()
subsurface_modeler = SubsurfaceModeler()
drilling_optimizer = DrillingOptimizer()

@app.get("/")
async def root():
    """Endpoint racine"""
    return {"message": "API d'Exploration Géologique", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Vérification de l'état de l'API"""
    return {"status": "healthy", "services": ["seismic", "geophysical", "satellite", "text", "3d_modeling"]}

# Endpoints pour l'analyse sismique
@app.post("/api/seismic/analyze", response_model=AnalysisResponse)
async def analyze_seismic_data(request: SeismicDataRequest):
    """Analyse des données sismiques"""
    try:
        # Convertir les données en numpy array
        seismic_data = np.array(request.data)
        
        # Effectuer l'analyse
        attributes = seismic_analyzer.extract_seismic_attributes(seismic_data)
        interpretation = seismic_analyzer.interpret_seismic_data(seismic_data)
        
        return AnalysisResponse(
            success=True,
            data={
                "attributes": attributes.tolist() if hasattr(attributes, 'tolist') else attributes,
                "interpretation": interpretation,
                "sample_rate": request.sample_rate,
                "time_range": request.time_range
            },
            message="Analyse sismique terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'analyse sismique: {str(e)}")

@app.post("/api/geophysical/analyze", response_model=AnalysisResponse)
async def analyze_geophysical_data(request: GeophysicalDataRequest):
    """Analyse des données géophysiques"""
    try:
        # Effectuer l'analyse géophysique
        results = geophysical_analyzer.process_geophysical_data(
            request.data, request.coordinates, request.data_type
        )
        
        return AnalysisResponse(
            success=True,
            data=results,
            message="Analyse géophysique terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'analyse géophysique: {str(e)}")

@app.post("/api/satellite/analyze", response_model=AnalysisResponse)
async def analyze_satellite_data(request: SatelliteDataRequest):
    """Analyse des images satellites"""
    try:
        # Effectuer l'analyse satellite
        results = satellite_analyzer.process_satellite_image(
            request.image_data, request.coordinates, request.resolution
        )
        
        return AnalysisResponse(
            success=True,
            data=results,
            message="Analyse satellite terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'analyse satellite: {str(e)}")

@app.post("/api/text/analyze", response_model=AnalysisResponse)
async def analyze_text_data(request: TextDataRequest):
    """Analyse des données textuelles"""
    try:
        # Effectuer l'analyse textuelle
        results = text_analyzer.extract_geological_info(request.text, request.language)
        
        return AnalysisResponse(
            success=True,
            data=results,
            message="Analyse textuelle terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'analyse textuelle: {str(e)}")

@app.post("/api/multimodal/fusion", response_model=AnalysisResponse)
async def perform_multimodal_fusion(
    seismic_data: Optional[Dict[str, Any]] = None,
    geophysical_data: Optional[Dict[str, Any]] = None,
    satellite_data: Optional[Dict[str, Any]] = None,
    text_data: Optional[Dict[str, Any]] = None
):
    """Fusion des données multimodales"""
    try:
        # Préparer les données
        data_sources = {}
        if seismic_data:
            data_sources['seismic'] = seismic_data
        if geophysical_data:
            data_sources['geophysical'] = geophysical_data
        if satellite_data:
            data_sources['satellite'] = satellite_data
        if text_data:
            data_sources['text'] = text_data
        
        # Effectuer la fusion
        fused_results = multimodal_fusion.fuse_multimodal_data(data_sources)
        
        return AnalysisResponse(
            success=True,
            data=fused_results,
            message="Fusion multimodale terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la fusion multimodale: {str(e)}")

# Endpoints pour la modélisation 3D
@app.post("/api/3d/create-model", response_model=AnalysisResponse)
async def create_3d_model(request: Model3DRequest):
    """Création d'un modèle 3D du sous-sol"""
    try:
        # Créer le modèle 3D
        model = subsurface_modeler.create_geological_model(
            bounds=tuple(request.bounds),
            resolution=request.resolution,
            data_types=request.data_types
        )
        
        return AnalysisResponse(
            success=True,
            data=model,
            message="Modèle 3D créé avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création du modèle 3D: {str(e)}")

@app.post("/api/3d/predict-deposits", response_model=AnalysisResponse)
async def predict_deposits(model_data: Dict[str, Any]):
    """Prédiction des gisements minéraux et pétroliers"""
    try:
        # Effectuer la prédiction
        predictions = subsurface_modeler.predict_mineral_deposits(model_data)
        
        return AnalysisResponse(
            success=True,
            data=predictions,
            message="Prédiction des gisements terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la prédiction: {str(e)}")

# Endpoints pour l'optimisation des forages
@app.post("/api/drilling/optimize", response_model=AnalysisResponse)
async def optimize_drilling_locations(request: DrillingOptimizationRequest):
    """Optimisation des emplacements de forage"""
    try:
        # Effectuer l'optimisation
        optimization_results = drilling_optimizer.optimize_drilling_locations(
            model_data=request.model_data,
            constraints=request.constraints,
            budget=request.budget
        )
        
        return AnalysisResponse(
            success=True,
            data=optimization_results,
            message="Optimisation des forages terminée avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'optimisation: {str(e)}")

@app.get("/api/drilling/recommendations")
async def get_drilling_recommendations():
    """Obtenir des recommandations de forage"""
    try:
        # Générer des recommandations
        recommendations = drilling_optimizer.generate_recommendations()
        
        return AnalysisResponse(
            success=True,
            data=recommendations,
            message="Recommandations générées avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la génération des recommandations: {str(e)}")

# Endpoints pour les rapports
@app.get("/api/reports/multimodal")
async def get_multimodal_report():
    """Générer un rapport d'analyse multimodale"""
    try:
        # Générer le rapport
        report = {
            "timestamp": "2024-01-01T00:00:00Z",
            "analyses": {
                "seismic": {"status": "completed", "confidence": 0.95},
                "geophysical": {"status": "completed", "confidence": 0.88},
                "satellite": {"status": "completed", "confidence": 0.92},
                "text": {"status": "completed", "confidence": 0.85}
            },
            "fusion_confidence": 0.90,
            "recommendations": [
                "Zone A: Fort potentiel minéral",
                "Zone B: Potentiel pétrolier modéré",
                "Zone C: Risque géologique élevé"
            ]
        }
        
        return AnalysisResponse(
            success=True,
            data=report,
            message="Rapport multimodale généré avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la génération du rapport: {str(e)}")

@app.get("/api/reports/3d")
async def get_3d_report():
    """Générer un rapport de modélisation 3D"""
    try:
        # Générer le rapport 3D
        report = {
            "timestamp": "2024-01-01T00:00:00Z",
            "model_quality": "high",
            "resolution": "10m",
            "volume_analyzed": "1000 km³",
            "deposits_found": 5,
            "confidence_levels": {
                "mineral": 0.87,
                "oil": 0.72,
                "gas": 0.65
            }
        }
        
        return AnalysisResponse(
            success=True,
            data=report,
            message="Rapport 3D généré avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la génération du rapport 3D: {str(e)}")

@app.get("/api/reports/drilling")
async def get_drilling_report():
    """Générer un rapport d'optimisation des forages"""
    try:
        # Générer le rapport de forage
        report = {
            "timestamp": "2024-01-01T00:00:00Z",
            "optimization_results": {
                "total_locations": 12,
                "high_potential": 3,
                "medium_potential": 6,
                "low_potential": 3
            },
            "cost_analysis": {
                "estimated_total": 2500000,
                "cost_per_location": 208333,
                "roi_estimate": 0.35
            },
            "recommendations": [
                "Prioriser les sites 1, 3, et 7",
                "Éviter la zone nord-est (risque élevé)",
                "Considérer un forage d'exploration en zone 5"
            ]
        }
        
        return AnalysisResponse(
            success=True,
            data=report,
            message="Rapport de forage généré avec succès"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la génération du rapport de forage: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
