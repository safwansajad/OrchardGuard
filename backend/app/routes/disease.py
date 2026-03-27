from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict
import io
from PIL import Image
import numpy as np
from app.ml.disease_model import DiseaseClassifier

router = APIRouter()
classifier = DiseaseClassifier()

@router.post("/predict")
async def predict_disease(file: UploadFile = File(...)) -> Dict:
    """
    Predict apple leaf disease from uploaded image
    
    Returns:
        - disease_name: Name of detected disease
        - confidence: Prediction confidence (0-100)
        - severity: Disease severity level
        - description: Disease information
    """
    try:
        # Read and validate image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Convert to RGB if necessary
        if image.mode != "RGB":
            image = image.convert("RGB")
        
        # Run inference
        result = classifier.predict(image)
        
        return {
            "success": True,
            "disease_name": result["disease_name"],
            "confidence": result["confidence"],
            "severity": result["severity"],
            "description": result["description"],
            "recommended_action": result["action"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@router.get("/diseases")
async def list_diseases() -> Dict:
    """
    Get list of detectable diseases
    """
    return {
        "diseases": [
            "Apple Scab",
            "Powdery Mildew",
            "Cedar Apple Rust",
            "Black Rot",
            "Healthy Leaf"
        ]
    }
