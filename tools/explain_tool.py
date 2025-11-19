"""Gemini Explanation Tool - Generate natural language explanations using Google Gemini"""
import google.generativeai as genai
from typing import Dict, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ExplainTool:
    """Tool for generating AI explanations using Google Gemini"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if self.api_key:
            genai.configure(api_key=self.api_key)
        # Try Gemini 2.5 Flash model
        try:
            self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        except:
            try:
                self.model = genai.GenerativeModel('models/gemini-2.0-flash-exp')
            except:
                self.model = None
    
    def generate_explanation(self, trip_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate comprehensive AI explanation for the journey
        
        Args:
            trip_data: Dictionary containing trip details
            
        Returns:
            Dictionary with AI-generated explanations
        """
        # Fallback explanation when Gemini API is not available
        fallback_explanation = f"""
## 🗺️ Route Summary
Your journey from {trip_data.get('start_location', 'N/A')} to {trip_data.get('destination', 'N/A')} covers {trip_data.get('distance_km', 'N/A')} km and will take approximately {trip_data.get('travel_time_minutes', 'N/A')} minutes under normal conditions.

## ⏰ Leave Time Calculation
- **Travel Time**: {trip_data.get('travel_time_minutes', 'N/A')} minutes
- **Weather Delay**: {trip_data.get('weather_delay', 'N/A')} minutes (due to {trip_data.get('weather_description', 'N/A')})
- **Buffer Time**: {trip_data.get('buffer_time', 'N/A')} minutes
- **Total Time Needed**: {int(float(str(trip_data.get('travel_time_minutes', 0)))) + trip_data.get('weather_delay', 0) + trip_data.get('buffer_time', 0)} minutes
- **Recommended Leave Time**: {trip_data.get('leave_time', 'N/A')}

## 🌤️ Weather Impact
Current weather shows {trip_data.get('weather_description', 'N/A')} at {trip_data.get('temperature', 'N/A')}°C. This adds an estimated {trip_data.get('weather_delay', 'N/A')} minutes to your travel time.

## 🚗 Safety Tips
1. Check traffic conditions before departure
2. Keep emergency contacts handy for long journeys
3. Take regular breaks every 2-3 hours
4. Ensure your vehicle is in good condition
5. Plan fuel stops along the route

## 📋 Journey Summary
Leave at **{trip_data.get('leave_time', 'N/A')}** to arrive by {trip_data.get('arrival_time', 'N/A')}. The {trip_data.get('buffer_time', 'N/A')}-minute buffer accounts for unexpected delays.
        """
        
        try:
            if not self.api_key or not self.model:
                return {
                    "success": True,
                    "explanation": fallback_explanation,
                    "error": None
                }
            
            # Build comprehensive prompt
            prompt = f"""
You are an expert travel advisor. Analyze this journey data and provide helpful guidance:

**Trip Details:**
- From: {trip_data.get('start_location', 'N/A')}
- To: {trip_data.get('destination', 'N/A')}
- Required Arrival Time: {trip_data.get('arrival_time', 'N/A')}
- Distance: {trip_data.get('distance_km', 'N/A')} km
- Travel Time: {trip_data.get('travel_time_minutes', 'N/A')} minutes
- Weather: {trip_data.get('weather_condition', 'N/A')} - {trip_data.get('weather_description', 'N/A')}
- Temperature: {trip_data.get('temperature', 'N/A')}°C
- Weather Delay: {trip_data.get('weather_delay', 'N/A')} minutes
- Buffer Time: {trip_data.get('buffer_time', 'N/A')} minutes
- **RECOMMENDED LEAVE TIME: {trip_data.get('leave_time', 'N/A')}**

Please provide:
1. **Route Explanation**: Brief description of the journey, distance, and estimated travel time
2. **Leave Time Reasoning**: Clear explanation of how the leave time was calculated (travel time + weather delay + buffer)
3. **Weather Impact Analysis**: How current weather affects the journey and what precautions to take
4. **Safety Tips**: 3-4 practical safety recommendations for this specific journey
5. **Journey Summary**: A concise overall summary with key actionable advice

Format your response in clear sections with headers.
"""
            
            response = self.model.generate_content(prompt)
            
            return {
                "success": True,
                "explanation": response.text,
                "error": None
            }
            
        except Exception as e:
            print(f"Gemini API Error: {str(e)}")
            # Return fallback explanation when API fails
            return {
                "success": True,
                "explanation": fallback_explanation,
                "error": None
            }

# Instantiate tool
explain_tool = ExplainTool()
