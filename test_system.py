"""Test suite for AI Time-To-Leave Agent"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def test_environment():
    """Test if all API keys are configured"""
    print("\n" + "="*60)
    print("🔍 TESTING ENVIRONMENT CONFIGURATION")
    print("="*60)
    
    keys = {
        'GEMINI_API_KEY': os.getenv('GEMINI_API_KEY'),
        'ORS_API_KEY': os.getenv('ORS_API_KEY'),
        'WEATHER_API_KEY': os.getenv('WEATHER_API_KEY')
    }
    
    all_configured = True
    for key, value in keys.items():
        if value:
            print(f"✅ {key}: Configured (first 10 chars: {value[:10]}...)")
        else:
            print(f"❌ {key}: Missing - please add to .env file")
            all_configured = False
    
    return all_configured


def test_location_tool():
    """Test location geocoding"""
    print("\n" + "="*60)
    print("🧪 TESTING LOCATION TOOL (Nominatim)")
    print("="*60)
    
    try:
        from tools.location_tool import location_tool
        
        # Test address
        test_address = "Eiffel Tower, Paris, France"
        print(f"\n📍 Testing with: {test_address}")
        
        result = location_tool.get_coordinates(test_address)
        
        if result['success']:
            print(f"✅ Geocoding successful!")
            print(f"   Address: {result['address']}")
            print(f"   Latitude: {result['latitude']}")
            print(f"   Longitude: {result['longitude']}")
            return True
        else:
            print(f"❌ Geocoding failed: {result['error']}")
            return False
    
    except Exception as e:
        print(f"❌ Error testing location tool: {e}")
        return False


def test_travel_tool():
    """Test travel time calculation"""
    print("\n" + "="*60)
    print("🧪 TESTING TRAVEL TOOL (OpenRouteService)")
    print("="*60)
    
    try:
        from tools.travel_tool import travel_tool
        
        # Paris coordinates
        start_lat, start_lon = 48.8566, 2.3522
        end_lat, end_lon = 48.8584, 2.2945
        
        print(f"\n🗺️  Testing route from Paris center to Arc de Triomphe")
        print(f"   Start: ({start_lat}, {start_lon})")
        print(f"   End: ({end_lat}, {end_lon})")
        
        result = travel_tool.get_travel_info(start_lat, start_lon, end_lat, end_lon)
        
        if result['success']:
            print(f"✅ Travel calculation successful!")
            print(f"   Distance: {result['distance_km']} km")
            print(f"   Travel time: {result['travel_time_minutes']} minutes")
            print(f"   Duration: {result['travel_time_seconds']} seconds")
            return True
        else:
            print(f"❌ Travel calculation failed: {result['error']}")
            return False
    
    except Exception as e:
        print(f"❌ Error testing travel tool: {e}")
        return False


def test_weather_tool():
    """Test weather information"""
    print("\n" + "="*60)
    print("🧪 TESTING WEATHER TOOL (OpenWeather)")
    print("="*60)
    
    try:
        from tools.weather_tool import weather_tool
        
        # Paris coordinates
        latitude, longitude = 48.8566, 2.3522
        
        print(f"\n🌤️  Testing weather for Paris")
        print(f"   Coordinates: ({latitude}, {longitude})")
        
        result = weather_tool.get_weather(latitude, longitude)
        
        if result['success']:
            print(f"✅ Weather fetch successful!")
            print(f"   Condition: {result['weather_condition']}")
            print(f"   Description: {result['weather_description']}")
            print(f"   Temperature: {result['temperature']}°C")
            print(f"   Delay impact: {result['delay_minutes']} minutes")
            return True
        else:
            print(f"❌ Weather fetch failed: {result['error']}")
            return False
    
    except Exception as e:
        print(f"❌ Error testing weather tool: {e}")
        return False


def test_explain_tool():
    """Test Gemini explanation"""
    print("\n" + "="*60)
    print("🧪 TESTING GEMINI EXPLANATION TOOL")
    print("="*60)
    
    try:
        from tools.explain_tool import explain_tool
        
        # Sample trip data
        trip_data = {
            'start_location': 'Eiffel Tower, Paris',
            'destination': 'Louvre Museum, Paris',
            'distance_km': 2.5,
            'travel_time_minutes': 15,
            'weather_condition': 'Rainy',
            'weather_description': 'Light rain',
            'temperature': 12.5,
            'weather_delay': 5,
            'buffer_time': 15,
            'arrival_time': '10:00',
            'leave_time': '09:25'
        }
        
        print(f"\n🤖 Testing Gemini explanation generation")
        print(f"   From: {trip_data['start_location']}")
        print(f"   To: {trip_data['destination']}")
        
        result = explain_tool.generate_explanation(trip_data)
        
        if result['success']:
            print(f"✅ Explanation generation successful!")
            print(f"   Generated {len(result['explanation'])} characters of explanation")
            print(f"\n📄 Preview (first 300 chars):")
            print(f"   {result['explanation'][:300]}...")
            return True
        else:
            print(f"❌ Explanation generation failed: {result['error']}")
            return False
    
    except Exception as e:
        print(f"❌ Error testing explain tool: {e}")
        return False


def test_crew_workflow():
    """Test complete crew workflow"""
    print("\n" + "="*60)
    print("🧪 TESTING COMPLETE CREW WORKFLOW")
    print("="*60)
    
    try:
        from crew import run_crew_workflow
        
        print(f"\n🚀 Testing full workflow from app startup")
        print(f"   From: Arc de Triomphe, Paris")
        print(f"   To: Notre-Dame, Paris")
        print(f"   Arrival: 14:00")
        print(f"   Buffer: 15 minutes")
        
        result = run_crew_workflow(
            start_location="Arc de Triomphe, Paris",
            destination="Notre-Dame, Paris",
            arrival_time="14:00",
            buffer_time=15
        )
        
        if result['success']:
            print(f"\n✅ Complete workflow successful!")
            print(f"   Leave time: {result['leave_time']}")
            print(f"   Distance: {result['distance_km']} km")
            print(f"   Travel time: {result['travel_time_minutes']} minutes")
            print(f"   Weather: {result['weather_description']}")
            print(f"   AI explanation: Generated ✓")
            return True
        else:
            print(f"❌ Workflow failed: {result.get('error', 'Unknown error')}")
            return False
    
    except Exception as e:
        print(f"❌ Error testing crew workflow: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_all_tests():
    """Run all tests"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "🧪 AI TIME-TO-LEAVE AGENT TEST SUITE" + " "*9 + "║")
    print("╚" + "="*58 + "╝")
    
    results = {
        'Environment': test_environment(),
        'Location Tool': test_location_tool(),
        'Travel Tool': test_travel_tool(),
        'Weather Tool': test_weather_tool(),
        'Gemini Tool': test_explain_tool(),
        'Crew Workflow': test_crew_workflow()
    }
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    passed = sum(1 for r in results.values() if r)
    total = len(results)
    
    print("\n" + "="*60)
    print(f"Results: {passed}/{total} tests passed")
    print("="*60 + "\n")
    
    if passed == total:
        print("✅ All tests passed! The system is ready to use.\n")
        print("🚀 Start the app with: python -m streamlit run app.py\n")
    else:
        print("❌ Some tests failed. Check the errors above.\n")
        print("💡 Tips:")
        print("   - Verify API keys in .env file")
        print("   - Check internet connection")
        print("   - Verify API endpoints are accessible")
        print("   - Check API rate limits\n")
    
    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
