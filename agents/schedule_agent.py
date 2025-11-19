"""Schedule Advisor Agent - Calculates optimal leave time"""
from crewai import Agent, Task

def create_schedule_advisor_agent():
    """Create the Schedule Advisor Agent"""
    
    agent = Agent(
        role="Schedule Advisor",
        goal="Calculate the optimal leave time based on travel time, weather delays, and buffer time",
        backstory="""You are a time management expert and logistics specialist.
        You understand the importance of timing and buffer planning.
        Your role is to ensure travelers leave at exactly the right time to arrive safely and on schedule.""",
        verbose=True,
        allow_delegation=False
    )
    
    return agent


def create_schedule_advisory_task(travel_time_minutes: float, weather_delay: int, 
                                   buffer_time: int, arrival_time: str):
    """Create a task for schedule planning"""
    
    task = Task(
        description=f"""
        Calculate the optimal leave time for a journey with these parameters:
        - Travel time: {travel_time_minutes} minutes
        - Weather delay: {weather_delay} minutes
        - Buffer time: {buffer_time} minutes
        - Required arrival time: {arrival_time}
        
        Formula: leave_time = arrival_time - (travel_time + weather_delay + buffer_time)
        
        Steps:
        1. Calculate total time needed: {travel_time_minutes} + {weather_delay} + {buffer_time} minutes
        2. Subtract from arrival time {arrival_time}
        3. Provide the recommended leave time
        4. Explain the breakdown of time allocation
        """,
        expected_output="""
        A schedule recommendation including:
        - Total time needed: X minutes
        - Breakdown: Travel (Y min) + Weather delay (Z min) + Buffer (W min)
        - Recommended leave time: [HH:MM]
        - Reason for this timing
        """,
        agent=create_schedule_advisor_agent()
    )
    
    return task
