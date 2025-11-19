# AI Time-To-Leave Agent

A fully functional multi-agent AI system that calculates the perfect time to leave for your destination using CrewAI and Google Gemini.

## 🎯 Features

✅ **Route Planning**: Uses Nominatim geocoding and OpenRouteService API to get real travel times and distances
✅ **Weather Analysis**: Fetches real-time weather and calculates weather-based delays
✅ **Smart Scheduling**: Calculates optimal leave time = arrival_time - (travel_time + weather_delay + buffer)
✅ **AI Explanations**: Google Gemini generates natural language explanations and safety tips
✅ **Multi-Agent Coordination**: CrewAI orchestrates multiple specialized agents
✅ **Beautiful UI**: Streamlit web interface with real-time results

## 🏗️ Architecture

### Agents
1. **Route Planner Agent**: Gets GPS coordinates, distance, and travel time
2. **Weather Analyst Agent**: Analyzes weather and calculates delays
3. **Schedule Advisor Agent**: Computes optimal leave time
4. **Gemini Explanation Agent**: Generates AI-powered guidance

### Tools
- `location_tool.py`: Nominatim geocoding
- `travel_tool.py`: OpenRouteService directions
- `weather_tool.py`: OpenWeather API integration
- `explain_tool.py`: Google Gemini API integration

### Core Files
- `app.py`: Streamlit UI application
- `crew.py`: CrewAI orchestration and workflow
- `requirements.txt`: Python dependencies
- `.env`: API key configuration

## 📦 Installation

### 1. Clone or Download the Project

```bash
cd "d:\AI Time-To-Leave Agent"
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Or using conda
conda create -n ttl-agent python=3.10
conda activate ttl-agent
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Edit the `.env` file with your API keys:

```
GEMINI_API_KEY=your_google_gemini_api_key
ORS_API_KEY=your_openrouteservice_api_key
WEATHER_API_KEY=your_openweather_api_key
```

#### Get API Keys

- **Google Gemini**: https://ai.google.dev (free tier available)
- **OpenRouteService**: https://openrouteservice.org (free tier: 40 requests/min)
- **OpenWeather**: https://openweathermap.org (free tier available)

## 🚀 Running the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 Usage

1. **Enter Start Location**: "Times Square, New York"
2. **Enter Destination**: "Central Park, New York"
3. **Set Required Arrival Time**: Use the time picker
4. **Set Buffer Time**: 15-30 minutes recommended
5. **Click "Calculate Leave Time"**
6. **View Results**: Get leave time, route info, weather impact, and AI guidance

## 🧠 Workflow

```
User Input
    ↓
[Step 1] Route Planner → Get GPS Coordinates + Travel Time + Distance
    ↓
[Step 2] Weather Analyst → Get Weather + Calculate Delay
    ↓
[Step 3] Schedule Advisor → Calculate Leave Time
    ↓
[Step 4] Gemini Agent → Generate AI Explanation
    ↓
Display Results in Streamlit UI
```

## 🌤️ Weather Delay Calculation

| Condition | Delay |
|-----------|-------|
| ⛈️ Thunderstorm | +15 min |
| ❄️ Snow | +12 min |
| 🌧️ Rain | +8 min |
| 🌫️ Fog | +5 min |
| 🌫️ Mist | +3 min |
| ☁️ Clouds | +2 min |
| ☀️ Clear | 0 min |

## ⏰ Leave Time Formula

```
Leave Time = Arrival Time - (Travel Time + Weather Delay + Buffer Time)
```

### Example
- Travel Time: 30 minutes
- Weather Delay: 5 minutes
- Buffer: 15 minutes
- Arrival Time: 09:00

**Leave Time = 09:00 - (30 + 5 + 15) = 08:10**

## 📊 Example Outputs

### Journey Summary
- Leave Time: 08:10
- Travel Distance: 3.5 km
- Travel Time: 30 minutes
- Weather: Rainy
- Weather Delay: 8 minutes

### AI-Powered Explanation
The system generates detailed guidance including:
- Route summary and recommendations
- Detailed leave time calculation breakdown
- Weather impact analysis
- Safety tips specific to your route
- Overall journey guidance

## 🛠️ Troubleshooting

### "GEMINI_API_KEY not configured"
- Make sure `.env` file exists in the project root
- Verify GEMINI_API_KEY is set correctly

### "Address not found"
- Use more specific addresses (include city/country)
- Try different address formats
- Example: "123 Main St, New York, USA" instead of just "New York"

### API Rate Limits
- OpenRouteService free tier: 40 requests/min
- OpenWeather free tier: 60 requests/min
- Consider upgrading if you hit rate limits

## 📝 Project Structure

```
AI-Time-To-Leave-Agent/
├── app.py                    # Streamlit UI
├── crew.py                   # CrewAI orchestration
├── requirements.txt          # Dependencies
├── .env                       # API keys
├── README.md                  # This file
│
├── agents/
│   ├── __init__.py
│   ├── route_agent.py         # Route planning agent
│   ├── weather_agent.py       # Weather analysis agent
│   ├── schedule_agent.py      # Schedule calculation agent
│   └── explanation_agent.py   # AI explanation agent
│
└── tools/
    ├── __init__.py
    ├── location_tool.py       # Nominatim geocoding
    ├── travel_tool.py         # OpenRouteService routing
    ├── weather_tool.py        # OpenWeather integration
    └── explain_tool.py        # Gemini explanation
```

## 🧪 Testing

To test individual components:

```python
# Test location geocoding
from tools.location_tool import location_tool
coords = location_tool.get_coordinates("Times Square, New York")

# Test travel information
from tools.travel_tool import travel_tool
travel = travel_tool.get_travel_info(40.7580, -73.9855, 40.7829, -73.9654)

# Test weather
from tools.weather_tool import weather_tool
weather = weather_tool.get_weather(40.7829, -73.9654)

# Test explanation
from tools.explain_tool import explain_tool
explanation = explain_tool.generate_explanation(trip_data)
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Submit pull requests

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **CrewAI**: Multi-agent AI orchestration framework
- **Google Gemini**: Advanced AI model for explanations
- **OpenRouteService**: Open-source routing engine
- **Nominatim**: Free geocoding service
- **OpenWeather**: Weather data API
- **Streamlit**: Python web app framework

## 🚀 Future Enhancements

- [ ] Historical traffic data integration
- [ ] Public transportation routing
- [ ] Multi-stop journey planning
- [ ] Real-time location sharing
- [ ] SMS notifications
- [ ] Calendar integration
- [ ] Historical accuracy analysis
- [ ] Mobile app version

## 📞 Support

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review API documentation
3. Check your .env configuration
4. Verify API keys are active and have sufficient quota

---

**Made with ❤️ using Python, CrewAI, and Gemini AI**

Enjoy your perfectly timed journeys! 🚗✨
