"""Location Tool - Convert addresses to GPS coordinates using Nominatim"""
import requests
from typing import Dict, Any
import re

class LocationTool:
    """Tool for geocoding addresses to GPS coordinates"""
    
    def __init__(self):
        self.nominatim_url = "https://nominatim.openstreetmap.org/search"
    
    def fix_common_typos(self, address: str) -> str:
        """
        Fix common typos in Indian city/state names
        """
        typo_corrections = {
            'ond': 'Aurangabad',
            'mumbay': 'Mumbai', 
            'deli': 'Delhi',
            'maharashtr': 'Maharashtra'
        }
        
        address_lower = address.lower()
        for typo, correction in typo_corrections.items():
            if typo in address_lower:
                return address_lower.replace(typo, correction)
        return address
    
    def extract_city_from_landmark(self, address: str) -> list:
        """
        Extract possible city names from landmark or temple names
        """
        # First fix typos
        corrected_address = self.fix_common_typos(address)
        
        # Known landmark to city mappings
        landmark_mappings = {
            'dagdusheth': 'Pune, Maharashtra',
            'ganpati': 'Pune, Maharashtra',
            'siddhivinayak': 'Mumbai, Maharashtra',
            'aurangabad': 'Aurangabad, Maharashtra',
            'shirdi': 'Shirdi, Maharashtra'
        }
        
        address_lower = corrected_address.lower()
        possible_locations = []
        
        # Check for known landmarks
        for landmark, location in landmark_mappings.items():
            if landmark in address_lower:
                possible_locations.append(location)
        
        # If it's a temple/mandir, try common temple cities
        if any(word in address_lower for word in ['temple', 'mandir', 'church', 'mosque', 'gurudwara']):
            # Add major religious cities as fallbacks
            possible_locations.extend([
                'Pune, Maharashtra',
                'Mumbai, Maharashtra', 
                'Delhi, India',
                'Varanasi, Uttar Pradesh'
            ])
        
        return possible_locations
    
    def extract_city_state(self, address: str) -> str:
        """
        Extract city and state from complex address for fallback geocoding
        """
        # First try landmark mapping
        landmark_locations = self.extract_city_from_landmark(address)
        if landmark_locations:
            return landmark_locations[0]  # Return first match
        
        # Common patterns to extract location info
        patterns = [
            r'([A-Za-z\s]+),\s*([A-Za-z\s]+)\s*\d+$',  # City, State PIN
            r'([A-Za-z\s]+),\s*([A-Za-z\s]+)$',        # City, State
            r'\b([A-Za-z\s]{3,}),\s*([A-Za-z\s]{3,})\b'  # Any City, State pattern
        ]
        
        for pattern in patterns:
            match = re.search(pattern, address)
            if match:
                city = match.group(1).strip()
                state = match.group(2).strip()
                return f"{city}, {state}"
        
        # If no pattern matches, try to extract just the last meaningful parts
        parts = [part.strip() for part in address.split(',') if part.strip()]
        if len(parts) >= 2:
            # Take last two non-numeric parts
            meaningful_parts = [part for part in parts if not part.isdigit() and not re.match(r'^\d+$', part)]
            if len(meaningful_parts) >= 2:
                return f"{meaningful_parts[-2]}, {meaningful_parts[-1]}"
        
        return address
    
    def get_coordinates(self, address: str) -> Dict[str, Any]:
        """
        Get GPS coordinates for a given address using Nominatim
        
        Args:
            address: The address to geocode
            
        Returns:
            Dictionary with latitude, longitude, and address details
        """
        try:
            params = {
                'q': address,
                'format': 'json',
                'limit': 1
            }
            headers = {
                'User-Agent': 'AI-Time-To-Leave-Agent/1.0'
            }
            
            response = requests.get(self.nominatim_url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if not data:
                # Try fallback with simplified address
                simplified_address = self.extract_city_state(address)
                if simplified_address != address:
                    print(f"Trying simplified address: {simplified_address}")
                    
                    # Retry with simplified address
                    params['q'] = simplified_address
                    response = requests.get(self.nominatim_url, params=params, headers=headers, timeout=10)
                    response.raise_for_status()
                    data = response.json()
                    
                    if data:
                        result = data[0]
                        return {
                            "success": True,
                            "latitude": float(result['lat']),
                            "longitude": float(result['lon']),
                            "address": f"{simplified_address} (simplified from: {address})",
                            "error": None
                        }
                
                return {
                    "success": False,
                    "error": f"Address not found: {address}",
                    "latitude": None,
                    "longitude": None
                }
            
            result = data[0]
            return {
                "success": True,
                "latitude": float(result['lat']),
                "longitude": float(result['lon']),
                "address": result.get('display_name', address),
                "error": None
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}",
                "latitude": None,
                "longitude": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error geocoding address: {str(e)}",
                "latitude": None,
                "longitude": None
            }

# Instantiate tool
location_tool = LocationTool()
