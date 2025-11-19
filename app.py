"""Streamlit UI for AI Time-To-Leave Agent"""
import streamlit as st
from datetime import datetime, time
import os
from dotenv import load_dotenv
from crew import run_crew_workflow

# Load environment variables
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="AI Time-To-Leave Agent",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
        .main {
            padding: 2rem;
        }
        .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
            font-size: 1.1rem;
        }
        .result-box {
            background-color: #f0f8ff;
            padding: 1.5rem;
            border-radius: 0.5rem;
            border-left: 4px solid #1f77b4;
            margin: 1rem 0;
        }
        .info-box {
            background-color: #e8f5e9;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
        }
        .warning-box {
            background-color: #fff3e0;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
        }
        .error-box {
            background-color: #ffebee;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("🚗 AI Time-To-Leave Agent")
st.markdown("**Powered by CrewAI + Google Gemini**")
st.markdown("Get the perfect leave time for your journey based on route, weather, and schedule.")

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")
    st.markdown("### API Configuration")
    
    # Check API keys
    gemini_key = os.getenv('GEMINI_API_KEY')
    ors_key = os.getenv('ORS_API_KEY')
    weather_key = os.getenv('WEATHER_API_KEY')
    
    col1, col2 = st.columns(2)
    with col1:
        gemini_status = "✅" if gemini_key else "❌"
        st.markdown(f"{gemini_status} Gemini API")
    with col2:
        ors_status = "✅" if ors_key else "❌"
        st.markdown(f"{ors_status} ORS API")
    
    col1, col2 = st.columns(2)
    with col1:
        weather_status = "✅" if weather_key else "❌"
        st.markdown(f"{weather_status} Weather API")
    
    st.markdown("---")
    st.info("💡 Make sure all API keys are configured in .env file")

# Main content
tab1, tab2, tab3 = st.tabs(["🗺️ Journey Planner", "📋 How It Works", "ℹ️ About"])

# TAB 1: Journey Planner
with tab1:
    st.header("Plan Your Journey")
    
    # Input Form
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📍 Locations")
        start_location = st.text_input(
            "Start Location",
            placeholder="e.g., Times Square, New York",
            help="Enter your starting address or location name"
        )
        
        destination = st.text_input(
            "Destination",
            placeholder="e.g., Central Park, New York",
            help="Enter your destination address or location name"
        )
    
    with col2:
        st.subheader("⏰ Timing")
        arrival_time = st.time_input(
            "Required Arrival Time",
            value=time(9, 0),
            help="What time do you need to arrive?"
        )
        
        buffer_time = st.slider(
            "Buffer Time (minutes)",
            min_value=5,
            max_value=60,
            value=15,
            step=5,
            help="Extra time for unexpected delays"
        )
    
    # Convert time object to string
    arrival_time_str = arrival_time.strftime("%H:%M")
    
    # Submit button
    st.markdown("---")
    submit_button = st.button(
        "🚀 Calculate Leave Time",
        use_container_width=True,
        type="primary"
    )
    
    # Process submission
    if submit_button:
        # Validation
        if not start_location or not destination:
            st.error("❌ Please enter both start location and destination")
        else:
            with st.spinner("🔄 Processing your journey... This may take a moment."):
                try:
                    # Run the crew workflow
                    result = run_crew_workflow(
                        start_location=start_location,
                        destination=destination,
                        arrival_time=arrival_time_str,
                        buffer_time=buffer_time
                    )
                    
                    # Display results
                    if result['success']:
                        st.markdown("---")
                        st.success("✅ Journey plan created successfully!")
                        
                        # Results Summary
                        st.subheader("📊 Journey Summary")
                        
                        col1, col2, col3, col4 = st.columns(4)
                        
                        with col1:
                            st.metric(
                                "🚀 Leave Time",
                                result['leave_time'],
                                help="What time you should leave"
                            )
                        
                        with col2:
                            st.metric(
                                "⏱️ Travel Time",
                                f"{result['travel_time_minutes']} min",
                                help="Estimated travel time"
                            )
                        
                        with col3:
                            st.metric(
                                "📏 Distance",
                                f"{result['distance_km']} km",
                                help="Total distance to travel"
                            )
                        
                        with col4:
                            st.metric(
                                "🌤️ Weather Delay",
                                f"{result['weather_delay_minutes']} min",
                                help="Additional time due to weather"
                            )
                        
                        # Detailed Information
                        st.markdown("---")
                        st.subheader("🔍 Detailed Information")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown("#### 📍 Route Information")
                            st.write(f"**From:** {result['start_location']}")
                            st.write(f"**To:** {result['destination']}")
                            st.write(f"**Distance:** {result['distance_km']} km")
                            st.write(f"**Travel Time:** {result['travel_time_minutes']} minutes")
                        
                        with col2:
                            st.markdown("#### 🌤️ Weather Information")
                            st.write(f"**Condition:** {result['weather_condition']}")
                            st.write(f"**Description:** {result['weather_description']}")
                            st.write(f"**Temperature:** {result['temperature']}°C")
                            st.write(f"**Delay Impact:** {result['weather_delay_minutes']} minutes")
                        
                        # Time Calculation Breakdown
                        st.markdown("---")
                        st.subheader("⏰ Leave Time Calculation")
                        
                        calculation_text = f"""
                        **Formula:** Leave Time = Arrival Time - (Travel Time + Weather Delay + Buffer)
                        
                        | Component | Duration |
                        |-----------|----------|
                        | Travel Time | {result['travel_time_minutes']} minutes |
                        | Weather Delay | {result['weather_delay_minutes']} minutes |
                        | Buffer Time | {result['buffer_time']} minutes |
                        | **Total Time Needed** | **{int(result['travel_time_minutes']) + result['weather_delay_minutes'] + result['buffer_time']} minutes** |
                        | Required Arrival | {result['arrival_time']} |
                        | **Recommended Leave Time** | **{result['leave_time']}** |
                        """
                        st.markdown(calculation_text)
                        
                        # AI Explanation
                        st.markdown("---")
                        st.subheader("🤖 AI-Powered Journey Guidance")
                        
                        if result['ai_explanation']:
                            st.markdown(result['ai_explanation'])
                        else:
                            st.warning("Could not generate AI explanation. Check your Gemini API key.")
                        
                        # Action Items
                        st.markdown("---")
                        st.subheader("✅ Quick Reminders")
                        
                        st.info(
                            f"""
                            ⏰ **Leave at: {result['leave_time']}**
                            
                            📍 **Travel: {result['distance_km']} km ({result['travel_time_minutes']} min)**
                            
                            🌤️ **Weather: {result['weather_condition']} - {result['weather_description']} ({result['temperature']}°C)**
                            
                            ⚠️ **Weather may add {result['weather_delay_minutes']} minutes to travel time**
                            """
                        )
                    else:
                        st.error(f"❌ Error: {result.get('error', 'Unknown error occurred')}")
                
                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.info("Make sure all API keys are configured in the .env file")

# TAB 2: How It Works
with tab2:
    st.header("How AI Time-To-Leave Agent Works")
    
    st.markdown("""
    ## 🧠 Multi-Agent AI System
    
    This application uses **CrewAI** to coordinate multiple AI agents that work together to give you 
    the perfect leave time:
    
    ### 🗺️ **Step 1: Route Planner Agent**
    - Converts your start location and destination into GPS coordinates
    - Uses Nominatim geocoding service
    - Calculates exact distance and travel time using OpenRouteService API
    - Provides route complexity assessment
    
    ### 🌤️ **Step 2: Weather Analyst Agent**
    - Fetches real-time weather conditions for your destination
    - Analyzes weather impact on travel:
      - ⛈️ Thunderstorm: +15 minutes delay
      - ❄️ Snow: +12 minutes delay
      - 🌧️ Rain: +8 minutes delay
      - 🌫️ Fog/Mist: +3-5 minutes delay
      - ☁️ Cloudy: +2 minutes delay
      - ☀️ Clear/Sunny: no delay
    - Provides safety recommendations
    
    ### ⏰ **Step 3: Schedule Advisor Agent**
    - Calculates optimal leave time using the formula:
      ```
      Leave Time = Arrival Time - (Travel Time + Weather Delay + Buffer)
      ```
    - Ensures you arrive safely with your buffer time intact
    
    ### 🤖 **Step 4: Gemini Explanation Agent**
    - Uses Google's Gemini AI to generate natural language explanations
    - Provides:
      - Route summary and recommendations
      - Detailed reasoning for leave time calculation
      - Weather impact analysis with precautions
      - Safety tips specific to your journey
      - Overall journey guidance
    
    ## 🔌 APIs Used
    
    | Service | Purpose |
    |---------|---------|
    | **Nominatim** | Free geocoding (address → GPS coordinates) |
    | **OpenRouteService** | Travel time & distance calculation |
    | **OpenWeather** | Real-time weather data |
    | **Google Gemini** | AI-powered explanations & guidance |
    
    ## 💡 Tips for Best Results
    
    1. **Use specific addresses**: "123 Main St, New York" works better than just "New York"
    2. **Check weather conditions**: Bad weather significantly affects travel time
    3. **Set realistic buffer time**: 15-30 minutes is typically recommended
    4. **Consider peak hours**: Urban routes may be slower during rush hours
    5. **Account for parking**: Add extra time if you need to find parking
    """)

# TAB 3: About
with tab3:
    st.header("About This Application")
    
    st.markdown("""
    ## 🚗 AI Time-To-Leave Agent
    
    An intelligent journey planning system that calculates the perfect time to leave for your 
    destination, accounting for:
    - ✅ Real travel time and distance
    - ✅ Live weather conditions and delays
    - ✅ Your required arrival time
    - ✅ Safety buffer time
    
    ### 🏗️ Architecture
    
    - **Frontend**: Streamlit web interface
    - **AI Orchestration**: CrewAI multi-agent framework
    - **AI Model**: Google Gemini for explanations
    - **APIs**: Nominatim, OpenRouteService, OpenWeather
    
    ### 📦 Technology Stack
    
    ```
    - Python 3.8+
    - Streamlit: Interactive UI
    - CrewAI: Multi-agent AI orchestration
    - google-generativeai: Gemini API integration
    - requests: API calls
    - python-dotenv: Environment configuration
    ```
    
    ### 🔑 Configuration
    
    You need the following API keys in your `.env` file:
    
    ```
    GEMINI_API_KEY=your_gemini_api_key
    ORS_API_KEY=your_openrouteservice_api_key
    WEATHER_API_KEY=your_openweather_api_key
    ```
    
    ### 📚 Learn More
    
    - **CrewAI**: https://github.com/joaomdmoura/crewai
    - **Google Gemini**: https://ai.google.dev
    - **OpenRouteService**: https://openrouteservice.org
    - **OpenWeather**: https://openweathermap.org
    - **Nominatim**: https://nominatim.org
    
    ### 📝 License
    
    This project is open source and available under the MIT License.
    
    ---
    
    **Made with ❤️ using AI and Modern Python**
    """)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; font-size: 0.9rem;'>
    🚗 AI Time-To-Leave Agent v1.0 | Powered by CrewAI + Gemini
    </div>
    """,
    unsafe_allow_html=True
)
