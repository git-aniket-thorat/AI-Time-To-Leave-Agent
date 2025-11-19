"""Gemini Explanation Agent - Generates AI-powered natural language explanations"""
from crewai import Agent, Task
from tools.explain_tool import explain_tool

def create_gemini_explanation_agent():
    """Create the Gemini Explanation Agent"""
    
    agent = Agent(
        role="AI Explanation Specialist",
        goal="Generate comprehensive, natural language explanations of the recommended leave time and journey details",
        backstory="""You are an expert communicator and travel advisor powered by advanced AI.
        Your role is to take complex travel data and explain it in a clear, helpful, and actionable way.
        You provide insights on routes, timing decisions, weather impacts, and safety recommendations.""",
        verbose=True,
        allow_delegation=False
    )
    
    return agent


def create_explanation_task(trip_data: dict):
    """Create a task for generating explanations"""
    
    task = Task(
        description=f"""
        Generate a comprehensive explanation of this journey using all the trip data provided.
        
        Trip Data:
        - From: {trip_data.get('start_location')}
        - To: {trip_data.get('destination')}
        - Distance: {trip_data.get('distance_km')} km
        - Travel time: {trip_data.get('travel_time_minutes')} minutes
        - Weather: {trip_data.get('weather_condition')} - {trip_data.get('weather_description')}
        - Temperature: {trip_data.get('temperature')}°C
        - Weather delay: {trip_data.get('weather_delay')} minutes
        - Buffer: {trip_data.get('buffer_time')} minutes
        - Arrival time: {trip_data.get('arrival_time')}
        - Leave time: {trip_data.get('leave_time')}
        
        Provide:
        1. Route explanation with distance and travel time
        2. Clear reasoning for the leave time calculation
        3. Weather impact analysis and precautions
        4. Safety tips for this specific journey
        5. Overall summary with actionable advice
        """,
        expected_output="""
        A comprehensive journey explanation including:
        - Route summary
        - Leave time calculation breakdown
        - Weather impact analysis
        - Safety recommendations
        - Overall journey guidance
        """,
        agent=create_gemini_explanation_agent()
    )
    
    return task
