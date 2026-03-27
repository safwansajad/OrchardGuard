import os
from typing import Dict
import asyncio

class WeatherService:
    """
    Weather data retrieval service
    Supports multiple weather API providers
    """
    
    def __init__(self):
        # API key from environment variable
        self.api_key = os.getenv("WEATHER_API_KEY", "")
        self.base_url = "https://api.openweathermap.org/data/2.5"
        
        # Defaults for Kashmir region
        self.default_location = {
            "latitude": 34.08,
            "longitude": 74.79
        }
    
    async def get_forecast(self, latitude: float, longitude: float) -> Dict:
        """
        Get weather forecast for location
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            
        Returns:
            Weather forecast data
        """
        if not self.api_key:
            # Return mock data for development
            return self._get_mock_weather(latitude, longitude)
        
        try:
            # TODO: Implement actual API call
            # For now, return mock data
            return self._get_mock_weather(latitude, longitude)
        except Exception as e:
            print(f"Weather API error: {e}")
            return self._get_mock_weather(latitude, longitude)
    
    async def get_current(self, latitude: float, longitude: float) -> Dict:
        """
        Get current weather conditions
        """
        forecast = await self.get_forecast(latitude, longitude)
        return forecast  # For now, same as forecast
    
    def _get_mock_weather(self, latitude: float, longitude: float) -> Dict:
        """
        Mock weather data for development/testing
        """
        return {
            "location": {
                "latitude": latitude,
                "longitude": longitude,
                "name": "Kashmir Valley"
            },
            "temperature": 18.5,  # Celsius
            "feels_like": 17.0,
            "humidity": 75,  # Percentage
            "rainfall": 0,  # mm
            "wind_speed": 5.5,  # km/h
            "wind_direction": "NW",
            "pressure": 1013,  # hPa
            "conditions": "Partly Cloudy",
            "forecast": {
                "today": {
                    "temp_min": 12,
                    "temp_max": 22,
                    "rainfall_probability": 20,
                    "conditions": "Partly Cloudy"
                },
                "tomorrow": {
                    "temp_min": 10,
                    "temp_max": 20,
                    "rainfall_probability": 40,
                    "conditions": "Cloudy"
                },
                "day_after": {
                    "temp_min": 8,
                    "temp_max": 18,
                    "rainfall_probability": 60,
                    "conditions": "Rain"
                }
            }
        }
    
    async def get_weather_by_city(self, city_name: str) -> Dict:
        """
        Get weather by city name
        """
        # Map common Kashmir cities to coordinates
        city_coords = {
            "srinagar": {"lat": 34.08, "lon": 74.79},
            "baramulla": {"lat": 34.20, "lon": 74.34},
            "anantnag": {"lat": 33.73, "lon": 75.15},
            "sopore": {"lat": 34.30, "lon": 74.47}
        }
        
        coords = city_coords.get(city_name.lower(), self.default_location)
        return await self.get_forecast(coords["lat"], coords["lon"])
    
    def parse_weather_alerts(self, weather_data: Dict) -> list:
        """
        Parse weather data for critical alerts
        """
        alerts = []
        
        temp = weather_data.get("temperature", 20)
        humidity = weather_data.get("humidity", 50)
        rainfall = weather_data.get("rainfall", 0)
        
        # Frost warning
        if temp <= 2:
            alerts.append({
                "type": "frost",
                "severity": "high",
                "message": "Frost warning: Temperature near freezing"
            })
        
        # Heavy rain
        if rainfall > 20:
            alerts.append({
                "type": "rainfall",
                "severity": "medium",
                "message": "Heavy rainfall expected"
            })
        
        # High humidity
        if humidity > 85:
            alerts.append({
                "type": "humidity",
                "severity": "medium",
                "message": "Very high humidity - disease risk increased"
            })
        
        return alerts
