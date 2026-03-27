from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Optional
from app.ml.risk_model import RiskAssessment
from app.utils.weather import WeatherService

router = APIRouter()
risk_assessment = RiskAssessment()
weather_service = WeatherService()

class LocationRequest(BaseModel):
    latitude: float
    longitude: float
    crop_stage: Optional[str] = "growing"

@router.post("/assess")
async def assess_risk(location: LocationRequest) -> Dict:
    """
    Assess crop risk based on weather conditions
    
    Parameters:
        - latitude: Location latitude
        - longitude: Location longitude
        - crop_stage: Current crop growth stage
    
    Returns:
        - frost_risk: Risk level (LOW/MEDIUM/HIGH)
        - disease_risk: Disease infection risk
        - humidity_risk: High humidity risk
        - overall_risk: Combined risk score
        - alerts: List of active alerts
    """
    try:
        # Get weather forecast
        weather_data = await weather_service.get_forecast(
            location.latitude,
            location.longitude
        )
        
        # Calculate risk scores
        risk_scores = risk_assessment.calculate_risk(
            weather_data=weather_data,
            crop_stage=location.crop_stage
        )
        
        return {
            "success": True,
            "location": {
                "lat": location.latitude,
                "lon": location.longitude
            },
            "frost_risk": risk_scores["frost_risk"],
            "disease_risk": risk_scores["disease_risk"],
            "humidity_risk": risk_scores["humidity_risk"],
            "overall_risk": risk_scores["overall_risk"],
            "alerts": risk_scores["alerts"],
            "weather": weather_data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Risk assessment failed: {str(e)}")

@router.get("/current/{latitude}/{longitude}")
async def get_current_risk(latitude: float, longitude: float) -> Dict:
    """
    Get current risk level for a location
    """
    try:
        weather_data = await weather_service.get_current(latitude, longitude)
        risk_scores = risk_assessment.calculate_risk(weather_data, "growing")
        
        return {
            "success": True,
            "overall_risk": risk_scores["overall_risk"],
            "alerts": risk_scores["alerts"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
