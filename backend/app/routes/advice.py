from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional

router = APIRouter()

class AdviceRequest(BaseModel):
    disease_name: Optional[str] = None
    disease_confidence: Optional[float] = 0.0
    frost_risk: Optional[str] = "LOW"
    disease_risk: Optional[str] = "LOW"
    humidity_risk: Optional[str] = "LOW"
    temperature: Optional[float] = 20.0
    humidity: Optional[float] = 50.0
    crop_stage: Optional[str] = "growing"

@router.post("/generate")
async def generate_advice(request: AdviceRequest) -> Dict:
    """
    Generate actionable recommendations based on disease detection and risk assessment
    
    Returns:
        - actions: List of recommended actions
        - priority: Action priority level
        - timing: When to take action
        - materials: Required materials/chemicals
    """
    try:
        actions = []
        priority = "NORMAL"
        timing = "No immediate action needed"
        materials = []
        
        # Disease-based advice
        if request.disease_name and request.disease_name != "Healthy Leaf":
            if request.disease_confidence > 0.7:
                priority = "HIGH"
                actions.append(get_disease_action(request.disease_name))
                materials.extend(get_treatment_materials(request.disease_name))
        
        # Frost risk advice
        if request.frost_risk == "HIGH":
            priority = "CRITICAL"
            actions.append({
                "action": "Frost Protection Required",
                "description": "Cover young plants tonight or use frost protection irrigation",
                "urgency": "immediate"
            })
            timing = "Tonight before sunset"
        
        # Disease infection risk advice
        if request.disease_risk == "HIGH" and request.humidity > 80:
            actions.append({
                "action": "Preventive Fungicide Application",
                "description": "High humidity and temperature favor disease spread. Apply preventive fungicide.",
                "urgency": "within_24h"
            })
            materials.append("Broad-spectrum fungicide")
            if priority != "CRITICAL":
                priority = "HIGH"
        
        # High humidity risk
        if request.humidity_risk == "HIGH":
            actions.append({
                "action": "Monitor Crop Closely",
                "description": "High humidity increases disease risk. Inspect leaves daily.",
                "urgency": "ongoing"
            })
        
        # Default advice if no risks
        if not actions:
            actions.append({
                "action": "Continue Regular Monitoring",
                "description": "No immediate threats detected. Continue routine crop care.",
                "urgency": "routine"
            })
        
        return {
            "success": True,
            "priority": priority,
            "actions": actions,
            "timing": timing,
            "materials": materials,
            "spray_recommended": len([a for a in actions if "spray" in a["action"].lower() or "fungicide" in a["description"].lower()]) > 0
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Advice generation failed: {str(e)}")

def get_disease_action(disease_name: str) -> Dict:
    """
    Get specific action for detected disease
    """
    disease_actions = {
        "Apple Scab": {
            "action": "Apply Fungicide for Apple Scab",
            "description": "Remove infected leaves. Apply myclobutanil or captan fungicide. Repeat every 7-10 days.",
            "urgency": "within_48h"
        },
        "Powdery Mildew": {
            "action": "Treat Powdery Mildew",
            "description": "Apply sulfur-based fungicide. Improve air circulation by pruning. Remove heavily infected shoots.",
            "urgency": "within_48h"
        },
        "Cedar Apple Rust": {
            "action": "Rust Treatment Required",
            "description": "Apply propiconazole or myclobutanil. Remove nearby cedar trees if possible.",
            "urgency": "within_72h"
        },
        "Black Rot": {
            "action": "Black Rot Management",
            "description": "Remove infected fruit and branches. Apply captan or thiophanate-methyl fungicide.",
            "urgency": "immediate"
        }
    }
    
    return disease_actions.get(disease_name, {
        "action": "Consult Agricultural Expert",
        "description": "Disease detected. Contact local agricultural extension office for guidance.",
        "urgency": "within_week"
    })

def get_treatment_materials(disease_name: str) -> List[str]:
    """
    Get required materials for disease treatment
    """
    materials_map = {
        "Apple Scab": ["Myclobutanil fungicide", "Captan fungicide", "Pruning shears"],
        "Powdery Mildew": ["Sulfur-based fungicide", "Pruning shears"],
        "Cedar Apple Rust": ["Propiconazole fungicide", "Myclobutanil fungicide"],
        "Black Rot": ["Captan fungicide", "Thiophanate-methyl fungicide", "Pruning tools"]
    }
    
    return materials_map.get(disease_name, ["Contact agricultural extension for guidance"])
