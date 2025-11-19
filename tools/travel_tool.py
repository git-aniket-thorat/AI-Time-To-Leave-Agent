"""Travel Tool - Get travel time and distance using OpenRouteService"""
import requests
from typing import Dict, Any
import os
import math
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class TravelTool:
    """Tool for calculating travel time and distance"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('ORS_API_KEY')
        self.base_url = "https://api.openrouteservice.org/v2/directions/driving-car"
    
    def calculate_distance_fallback(self, start_lat: float, start_lon: float, 
                                   end_lat: float, end_lon: float) -> Dict[str, Any]:
        """
        Fallback method to calculate distance using Haversine formula
        and estimate travel time based on average speed
        """
        try:
            # Haversine formula for distance calculation
            R = 6371  # Earth's radius in kilometers
            
            lat1_rad = math.radians(start_lat)
            lat2_rad = math.radians(end_lat)
            delta_lat = math.radians(end_lat - start_lat)
            delta_lon = math.radians(end_lon - start_lon)
            
            a = (math.sin(delta_lat/2) * math.sin(delta_lat/2) + 
                 math.cos(lat1_rad) * math.cos(lat2_rad) * 
                 math.sin(delta_lon/2) * math.sin(delta_lon/2))
            c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
            distance_km = R * c
            
            # Estimate travel time (assuming average speed of 60 km/h)
            average_speed_kmh = 60
            travel_time_hours = distance_km / average_speed_kmh
            travel_time_minutes = travel_time_hours * 60
            
            return {
                "success": True,
                "travel_time_seconds": int(travel_time_minutes * 60),
                "travel_time_minutes": round(travel_time_minutes, 2),
                "distance_km": round(distance_km, 2),
                "error": None,
                "fallback_used": True
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Fallback calculation failed: {str(e)}",
                "travel_time_seconds": None,
                "distance_km": None,
                "travel_time_minutes": None,
                "fallback_used": True
            }
    
    def get_travel_info(self, start_lat: float, start_lon: float, 
                       end_lat: float, end_lon: float) -> Dict[str, Any]:
        """
        Get travel time and distance between two coordinates
        
        Args:
            start_lat: Starting latitude
            start_lon: Starting longitude
            end_lat: Ending latitude
            end_lon: Ending longitude
            
        Returns:
            Dictionary with travel time (seconds), distance (meters), and duration (minutes)
        """
        try:
            if not self.api_key:
                return {
                    "success": False,
                    "error": "ORS_API_KEY not configured",
                    "travel_time_seconds": None,
                    "distance_km": None,
                    "travel_time_minutes": None
                }
            
            headers = {
                'Authorization': self.api_key,
                'Content-Type': 'application/json; charset=utf-8'
            }
            
            # Use POST with JSON body instead of GET with params
            body = {
                'coordinates': [[start_lon, start_lat], [end_lon, end_lat]]
            }
            
            response = requests.post(self.base_url, headers=headers, json=body, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if 'routes' not in data or len(data['routes']) == 0:
                return {
                    "success": False,
                    "error": "No route found",
                    "travel_time_seconds": None,
                    "distance_km": None,
                    "travel_time_minutes": None
                }
            
            route = data['routes'][0]
            summary = route['summary']
            duration = summary['duration']  # in seconds
            distance = summary['distance']  # in meters
            
            return {
                "success": True,
                "travel_time_seconds": int(duration),
                "travel_time_minutes": round(duration / 60, 2),
                "distance_km": round(distance / 1000, 2),
                "error": None
            }
            
        except requests.exceptions.RequestException as e:
            print(f"ORS API failed, using fallback calculation: {str(e)}")
            return self.calculate_distance_fallback(start_lat, start_lon, end_lat, end_lon)
        except Exception as e:
            print(f"ORS API error, using fallback calculation: {str(e)}")
            return self.calculate_distance_fallback(start_lat, start_lon, end_lat, end_lon)

# Instantiate tool
travel_tool = TravelTool()
