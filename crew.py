"""CrewAI Orchestration - Coordinates all agents in the workflow"""
from datetime import datetime, timedelta
from tools.location_tool import location_tool
from tools.travel_tool import travel_tool
from tools.weather_tool import weather_tool
from tools.explain_tool import explain_tool


class TimeToLeaveCrew:
    """Main crew orchestrator for the Time-To-Leave Agent"""
    
    def __init__(self):
        self.trip_data = {}
    
    def calculate_leave_time(self, travel_minutes: float, weather_delay: int, 
                            buffer_minutes: int, arrival_time: str) -> str:
        """
        Calculate leave time: arrival_time - (travel_time + weather_delay + buffer)
        
        Args:
            travel_minutes: Travel time in minutes
            weather_delay: Weather-related delay in minutes
            buffer_minutes: Buffer time in minutes
            arrival_time: Required arrival time (HH:MM format)
            
        Returns:
            Leave time as string (HH:MM format)
        """
        try:
            # Parse arrival time
            arrival = datetime.strptime(arrival_time, "%H:%M")
            
            # Calculate total time needed
            total_delay = int(travel_minutes) + weather_delay + buffer_minutes
            
            # Subtract from arrival time
            leave_datetime = arrival - timedelta(minutes=total_delay)
            
            # Handle day boundary
            if leave_datetime.day < arrival.day:
                leave_datetime = leave_datetime.replace(day=arrival.day)
            
            return leave_datetime.strftime("%H:%M")
        
        except Exception as e:
            print(f"Error calculating leave time: {e}")
            return "Error"
    
    def run_workflow(self, start_location: str, destination: str, 
                    arrival_time: str, buffer_time: int = 15) -> dict:
        """
        Run the complete Time-To-Leave workflow
        
        Args:
            start_location: Starting location name
            destination: Destination name
            arrival_time: Required arrival time (HH:MM format)
            buffer_time: Optional buffer time in minutes (default: 15)
            
        Returns:
            Dictionary with complete journey information and AI explanation
        """
        
        print("\n" + "="*60)
        print("🚗 AI TIME-TO-LEAVE AGENT - CrewAI WORKFLOW")
        print("="*60)
        
        # Store trip basic info
        self.trip_data = {
            'start_location': start_location,
            'destination': destination,
            'arrival_time': arrival_time,
            'buffer_time': buffer_time
        }
        
        try:
            # STEP 1: Get coordinates for start location
            print("\n📍 STEP 1: Getting GPS coordinates for start location...")
            start_coords = location_tool.get_coordinates(start_location)
            
            if not start_coords['success']:
                return {
                    'success': False,
                    'error': f"Could not geocode start location: {start_coords['error']}"
                }
            
            print(f"✓ Start location: {start_coords['address']}")
            print(f"  Coordinates: ({start_coords['latitude']}, {start_coords['longitude']})")
            
            # STEP 2: Get coordinates for destination
            print("\n📍 STEP 2: Getting GPS coordinates for destination...")
            dest_coords = location_tool.get_coordinates(destination)
            
            if not dest_coords['success']:
                return {
                    'success': False,
                    'error': f"Could not geocode destination: {dest_coords['error']}"
                }
            
            print(f"✓ Destination: {dest_coords['address']}")
            print(f"  Coordinates: ({dest_coords['latitude']}, {dest_coords['longitude']})")
            
            # STEP 3: Get travel time and distance
            print("\n🛣️  STEP 3: Calculating travel time and distance...")
            travel_info = travel_tool.get_travel_info(
                start_coords['latitude'], start_coords['longitude'],
                dest_coords['latitude'], dest_coords['longitude']
            )
            
            if not travel_info['success']:
                return {
                    'success': False,
                    'error': f"Could not calculate travel info: {travel_info['error']}"
                }
            
            print(f"✓ Distance: {travel_info['distance_km']} km")
            print(f"  Travel time: {travel_info['travel_time_minutes']} minutes")
            
            # STEP 4: Get weather information
            print("\n🌤️  STEP 4: Analyzing weather conditions...")
            weather_info = weather_tool.get_weather(
                dest_coords['latitude'], dest_coords['longitude']
            )
            
            if not weather_info['success']:
                print(f"⚠️  Warning: Could not get weather: {weather_info['error']}")
                weather_info = {
                    'success': True,
                    'weather_condition': 'Unknown',
                    'weather_description': 'Unable to retrieve',
                    'temperature': 0,
                    'delay_minutes': 0
                }
            
            print(f"✓ Weather: {weather_info['weather_condition']}")
            print(f"  Description: {weather_info['weather_description']}")
            print(f"  Temperature: {weather_info['temperature']}°C")
            print(f"  Estimated delay: {weather_info['delay_minutes']} minutes")
            
            # STEP 5: Calculate leave time
            print("\n⏰ STEP 5: Calculating optimal leave time...")
            leave_time = self.calculate_leave_time(
                travel_info['travel_time_minutes'],
                weather_info['delay_minutes'],
                buffer_time,
                arrival_time
            )
            
            print(f"✓ Leave time: {leave_time}")
            print(f"  Calculation breakdown:")
            print(f"    - Travel time: {travel_info['travel_time_minutes']} min")
            print(f"    - Weather delay: {weather_info['delay_minutes']} min")
            print(f"    - Buffer: {buffer_time} min")
            total_time = int(travel_info['travel_time_minutes']) + weather_info['delay_minutes'] + buffer_time
            print(f"    - Total: {total_time} min before arrival time {arrival_time}")
            
            # Update trip data
            self.trip_data.update({
                'distance_km': travel_info['distance_km'],
                'travel_time_minutes': travel_info['travel_time_minutes'],
                'weather_condition': weather_info['weather_condition'],
                'weather_description': weather_info['weather_description'],
                'temperature': weather_info['temperature'],
                'weather_delay': weather_info['delay_minutes'],
                'leave_time': leave_time
            })
            
            # STEP 6: Generate AI explanation
            print("\n🤖 STEP 6: Generating AI explanation...")
            explanation_result = explain_tool.generate_explanation(self.trip_data)
            
            if not explanation_result['success']:
                print(f"⚠️  Warning: Could not generate explanation: {explanation_result['error']}")
                ai_explanation = "Could not generate AI explanation. Please check your Gemini API key."
            else:
                ai_explanation = explanation_result['explanation']
                print("✓ AI explanation generated successfully")
            
            print("\n" + "="*60)
            print("✅ WORKFLOW COMPLETED SUCCESSFULLY")
            print("="*60)
            
            # Return complete result
            return {
                'success': True,
                'leave_time': leave_time,
                'arrival_time': arrival_time,
                'distance_km': travel_info['distance_km'],
                'travel_time_minutes': travel_info['travel_time_minutes'],
                'weather_condition': weather_info['weather_condition'],
                'weather_description': weather_info['weather_description'],
                'temperature': weather_info['temperature'],
                'weather_delay_minutes': weather_info['delay_minutes'],
                'buffer_time': buffer_time,
                'start_location': start_location,
                'destination': destination,
                'ai_explanation': ai_explanation
            }
        
        except Exception as e:
            print(f"\n❌ Workflow error: {str(e)}")
            return {
                'success': False,
                'error': f"Workflow failed: {str(e)}"
            }


# Create global crew instance
crew_instance = TimeToLeaveCrew()


def run_crew_workflow(start_location: str, destination: str, 
                     arrival_time: str, buffer_time: int = 15) -> dict:
    """
    Public function to run the crew workflow
    
    Args:
        start_location: Starting location name
        destination: Destination name
        arrival_time: Required arrival time (HH:MM format)
        buffer_time: Optional buffer time in minutes (default: 15)
        
    Returns:
        Complete journey information and AI explanation
    """
    return crew_instance.run_workflow(start_location, destination, arrival_time, buffer_time)
