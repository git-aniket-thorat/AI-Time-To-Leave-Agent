"""Route Planner Agent - Plans routes and calculates travel metrics"""
from crewai import Agent, Task
from tools.location_tool import location_tool
from tools.travel_tool import travel_tool

def create_route_planner_agent():
    """Create the Route Planner Agent"""
    
    agent = Agent(
        role="Route Planner",
        goal="Find the optimal route, GPS coordinates, travel time, and distance between two locations",
        backstory="""You are an expert route planner with deep knowledge of navigation systems.
        Your role is to accurately determine travel times, distances, and provide route information.
        You use geocoding and travel APIs to get precise routing information.""",
        verbose=True,
        allow_delegation=False
    )
    
    return agent


def create_route_planning_task(start_location: str, destination: str):
    """Create a task for route planning"""
    
    task = Task(
        description=f"""
        Plan the route from '{start_location}' to '{destination}'.
        
        Steps:
        1. Get GPS coordinates for '{start_location}' using geocoding
        2. Get GPS coordinates for '{destination}' using geocoding
        3. Calculate travel time and distance between the two locations
        4. Provide a summary with:
           - Start location coordinates
           - Destination coordinates
           - Distance in kilometers
           - Travel time in minutes
           - Estimated route complexity
        """,
        expected_output="""
        A detailed route plan including:
        - Start location (name and coordinates)
        - Destination (name and coordinates)
        - Distance: X.XX km
        - Travel time: X minutes
        - Route assessment
        """,
        agent=create_route_planner_agent()
    )
    
    return task
