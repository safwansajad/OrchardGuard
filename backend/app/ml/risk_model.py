from typing import Dict, List
import numpy as np

class RiskAssessment:
    """
    Weather-based crop risk assessment model
    """
    
    def __init__(self):
        self.frost_threshold = 2.0  # Celsius
        self.disease_temp_range = (15, 25)  # Optimal disease temp
        self.disease_humidity_threshold = 80  # Percentage
    
    def calculate_risk(self, weather_data: Dict, crop_stage: str = "growing") -> Dict:
        """
        Calculate crop risk based on weather conditions
        
        Args:
            weather_data: Weather forecast data
            crop_stage: Current crop growth stage
            
        Returns:
            Dictionary with risk scores and alerts
        """
        # Extract weather parameters
        temp = weather_data.get("temperature", 20)
        humidity = weather_data.get("humidity", 50)
        rainfall = weather_data.get("rainfall", 0)
        wind_speed = weather_data.get("wind_speed", 0)
        
        # Calculate individual risks
        frost_risk = self._assess_frost_risk(temp, crop_stage)
        disease_risk = self._assess_disease_risk(temp, humidity, rainfall)
        humidity_risk = self._assess_humidity_risk(humidity)
        
        # Calculate overall risk
        overall_risk = self._calculate_overall_risk(
            frost_risk, disease_risk, humidity_risk
        )
        
        # Generate alerts
        alerts = self._generate_alerts(
            frost_risk, disease_risk, humidity_risk, temp, humidity
        )
        
        return {
            "frost_risk": frost_risk,
            "disease_risk": disease_risk,
            "humidity_risk": humidity_risk,
            "overall_risk": overall_risk,
            "alerts": alerts,
            "risk_score": self._get_numeric_score(overall_risk)
        }
    
    def _assess_frost_risk(self, temperature: float, crop_stage: str) -> str:
        """
        Assess frost risk based on temperature
        """
        # Critical stages for frost damage
        critical_stages = ["flowering", "fruit_set", "early_fruit"]
        
        if temperature <= 0:
            return "CRITICAL" if crop_stage in critical_stages else "HIGH"
        elif temperature <= self.frost_threshold:
            return "HIGH" if crop_stage in critical_stages else "MEDIUM"
        elif temperature <= 5:
            return "MEDIUM" if crop_stage in critical_stages else "LOW"
        else:
            return "LOW"
    
    def _assess_disease_risk(self, temperature: float, humidity: float, rainfall: float) -> str:
        """
        Assess disease infection risk
        """
        risk_score = 0
        
        # Temperature in optimal range for disease
        if self.disease_temp_range[0] <= temperature <= self.disease_temp_range[1]:
            risk_score += 2
        
        # High humidity
        if humidity >= self.disease_humidity_threshold:
            risk_score += 2
        elif humidity >= 70:
            risk_score += 1
        
        # Rainfall increases disease risk
        if rainfall > 10:
            risk_score += 2
        elif rainfall > 5:
            risk_score += 1
        
        # Convert score to risk level
        if risk_score >= 5:
            return "HIGH"
        elif risk_score >= 3:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _assess_humidity_risk(self, humidity: float) -> str:
        """
        Assess risk from high humidity
        """
        if humidity >= 85:
            return "HIGH"
        elif humidity >= 75:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _calculate_overall_risk(self, frost_risk: str, disease_risk: str, humidity_risk: str) -> str:
        """
        Calculate combined overall risk level
        """
        risk_values = {
            "LOW": 1,
            "MEDIUM": 2,
            "HIGH": 3,
            "CRITICAL": 4
        }
        
        # Get numeric values
        frost_val = risk_values.get(frost_risk, 0)
        disease_val = risk_values.get(disease_risk, 0)
        humidity_val = risk_values.get(humidity_risk, 0)
        
        # Calculate weighted average (frost has higher weight)
        overall_score = (frost_val * 2 + disease_val * 1.5 + humidity_val) / 4.5
        
        # Convert back to categorical
        if overall_score >= 3.5:
            return "CRITICAL"
        elif overall_score >= 2.5:
            return "HIGH"
        elif overall_score >= 1.5:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _generate_alerts(self, frost_risk: str, disease_risk: str, 
                        humidity_risk: str, temp: float, humidity: float) -> List[Dict]:
        """
        Generate specific alerts for farmer
        """
        alerts = []
        
        # Frost alerts
        if frost_risk in ["HIGH", "CRITICAL"]:
            alerts.append({
                "type": "FROST_WARNING",
                "severity": frost_risk,
                "message": f"Frost risk detected. Temperature: {temp}°C. Protect sensitive plants.",
                "action_required": True
            })
        
        # Disease alerts
        if disease_risk == "HIGH":
            alerts.append({
                "type": "DISEASE_WARNING",
                "severity": "HIGH",
                "message": f"High disease infection risk. Temp: {temp}°C, Humidity: {humidity}%",
                "action_required": True
            })
        
        # Humidity alerts
        if humidity_risk == "HIGH":
            alerts.append({
                "type": "HUMIDITY_WARNING",
                "severity": "MEDIUM",
                "message": f"High humidity ({humidity}%) increases disease risk. Monitor crops closely.",
                "action_required": False
            })
        
        # Good conditions
        if not alerts:
            alerts.append({
                "type": "FAVORABLE",
                "severity": "LOW",
                "message": "Weather conditions are favorable. Continue regular monitoring.",
                "action_required": False
            })
        
        return alerts
    
    def _get_numeric_score(self, risk_level: str) -> int:
        """
        Convert risk level to numeric score (0-100)
        """
        scores = {
            "LOW": 20,
            "MEDIUM": 50,
            "HIGH": 80,
            "CRITICAL": 100
        }
        return scores.get(risk_level, 0)
