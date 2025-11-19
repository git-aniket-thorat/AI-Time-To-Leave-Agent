"""Weather Analyst Agent - Analyzes weather and calculates delays"""
from crewai import Agent, Task
from tools.weather_tool import weather_tool

def create_weather_analyst_agent():
    """Create the Weather Analyst Agent"""
    
    agent = Agent(
        role="Weather Analyst",
        goal="Analyze weather conditions and determine travel delays based on weather patterns",
        backstory="""You are an experienced meteorologist and travel safety expert.
        You understand how weather affects travel times and safety.
        Your expertise helps travelers prepare for weather-related challenges and delays.""",
        verbose=True,
        allow_delegation=False
    )
    
    return agent


def create_weather_analysis_task(latitude: float, longitude: float):
    """Create a task for weather analysis"""
    
    task = Task(
        description=f"""
        Analyze weather conditions at coordinates ({latitude}, {longitude}).
        
        Steps:
        1. Get current weather conditions
        2. Analyze weather for travel impact:
           - Rain: +8 minutes delay
           - Snow: +12 minutes delay
           - Thunderstorm: +15 minutes delay
           - Fog/Mist: +3-5 minutes delay
           - Clouds: +2 minutes delay
           - Clear/Sunny: no delay
        3. Provide weather safety assessment
        4. Summarize:
           - Current weather condition
           - Temperature
           - Recommended delay in minutes
           - Safety concerns
        """,
        expected_output="""
        A weather analysis report including:
        - Current weather: [condition]
        - Temperature: [temp]°C
        - Recommended travel delay: X minutes
        - Weather-related safety advice
        - Impact on travel safety
        """,
        agent=create_weather_analyst_agent()
    )
    
    return task
