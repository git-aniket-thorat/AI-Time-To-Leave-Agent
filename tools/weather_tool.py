"""Weather Tool - Get weather conditions and calculate delay using OpenWeather"""
import requests
from typing import Dict, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class WeatherTool:
    """Tool for getting weather and calculating weather-based delays"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('WEATHER_API_KEY')
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    def calculate_weather_delay(self, weather_condition: str) -> int:
        """
        Calculate delay in minutes based on weather condition
        
        Args:
            weather_condition: Weather condition string
            
        Returns:
            Delay in minutes
        """
        condition = weather_condition.lower()
        
        # Weather delay mapping
        delay_map = {
            'thunderstorm': 15,
            'storm': 15,
            'rain': 8,
            'rainy': 8,
            'drizzle': 5,
            'snow': 12,
            'sleet': 12,
            'fog': 5,
            'mist': 3,
            'clouds': 2,
            'cloudy': 2,
            'clear': 0,
            'sunny': 0,
            'haze': 4
        }
        
        # Check for exact matches
        for key, delay in delay_map.items():
            if key in condition:
                return delay
        
        return 0  # Default no delay
    
    def get_weather(self, latitude: float, longitude: float) -> Dict[str, Any]:
        """
        Get weather conditions for given coordinates
        
        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            
        Returns:
            Dictionary with weather info and calculated delay
        """
        try:
            if not self.api_key:
                return {
                    "success": False,
                    "error": "WEATHER_API_KEY not configured",
                    "weather_condition": None,
                    "weather_description": None,
                    "temperature": None,
                    "delay_minutes": None
                }
            
            params = {
                'lat': latitude,
                'lon': longitude,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if 'weather' not in data or len(data['weather']) == 0:
                return {
                    "success": False,
                    "error": "No weather data found",
                    "weather_condition": None,
                    "weather_description": None,
                    "temperature": None,
                    "delay_minutes": None
                }
            
            weather = data['weather'][0]
            condition = weather['main']
            description = weather['description']
            temperature = data['main']['temp']
            
            # Calculate delay based on condition
            delay = self.calculate_weather_delay(description)
            
            return {
                "success": True,
                "weather_condition": condition,
                "weather_description": description.capitalize(),
                "temperature": round(temperature, 1),
                "delay_minutes": delay,
                "error": None
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Weather API request failed: {str(e)}",
                "weather_condition": None,
                "weather_description": None,
                "temperature": None,
                "delay_minutes": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error getting weather: {str(e)}",
                "weather_condition": None,
                "weather_description": None,
                "temperature": None,
                "delay_minutes": None
            }

# Instantiate tool
weather_tool = WeatherTool()
