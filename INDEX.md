# 📚 AI Time-To-Leave Agent - Complete Documentation Index

## 🎯 Quick Navigation

### For First-Time Users
1. **Start here**: [QUICKSTART.md](QUICKSTART.md) - 30 seconds to run
2. **Need help**: [INSTALLATION.md](INSTALLATION.md) - Step-by-step guide
3. **Full docs**: [README.md](README.md) - Complete documentation

### For Developers
1. **System architecture**: [README.md](README.md#🏗️-architecture)
2. **Code structure**: [README.md](README.md#📝-project-structure)
3. **Testing**: Run `python test_system.py`
4. **Customization**: See [README.md](README.md#-contributing)

---

## 📁 Project Structure

```
AI-Time-To-Leave-Agent/
│
├── 📄 Documentation
│   ├── README.md              # Full documentation
│   ├── QUICKSTART.md          # 30-second setup
│   ├── INSTALLATION.md        # Detailed installation
│   ├── INDEX.md               # This file
│   └── .env                   # API keys (pre-configured ✓)
│
├── 🎯 Main Files
│   ├── app.py                 # Streamlit UI (run this!)
│   ├── crew.py                # CrewAI orchestration
│   ├── test_system.py         # System tests
│   ├── requirements.txt        # Dependencies
│   └── setup.py               # Setup helper
│
├── 🚀 Startup Scripts
│   ├── run.bat                # Windows quick start
│   └── run.sh                 # macOS/Linux quick start
│
├── 🤖 agents/ (AI agents)
│   ├── route_agent.py         # Route planning agent
│   ├── weather_agent.py       # Weather analysis agent
│   ├── schedule_agent.py      # Schedule calculation agent
│   ├── explanation_agent.py   # AI explanation agent
│   └── __init__.py
│
└── 🔧 tools/ (API integrations)
    ├── location_tool.py       # Nominatim geocoding
    ├── travel_tool.py         # OpenRouteService routing
    ├── weather_tool.py        # OpenWeather API
    ├── explain_tool.py        # Gemini explanations
    └── __init__.py
```

---

## 🚀 Quick Start Guide

### ⚡ Fastest Way (1 minute)

**Windows**:
```powershell
.\run.bat
```

**macOS/Linux**:
```bash
chmod +x run.sh
./run.sh
```

### 📝 Manual Way (2 minutes)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run tests (optional but recommended)
python test_system.py

# 3. Start the app
python -m streamlit run app.py
```

---

## 🎨 Using the Application

### Input Fields
- **Start Location**: Your starting point (e.g., "Times Square, New York")
- **Destination**: Where you're going (e.g., "Central Park, New York")
- **Arrival Time**: When you need to arrive (24-hour format)
- **Buffer Time**: Extra safety time in minutes (default: 15)

### Output Information
- **Leave Time**: Recommended departure time
- **Distance**: Total distance in km
- **Travel Time**: Estimated journey duration
- **Weather Impact**: Current weather and delay
- **AI Explanation**: Gemini-powered guidance

---

## 🔧 System Components

### 1️⃣ Route Planner Agent
**Role**: Find routes, distances, and travel times
- **Tools**: OpenRouteService API, Nominatim geocoding
- **Input**: Start location, destination
- **Output**: GPS coordinates, distance, travel time

### 2️⃣ Weather Analyst Agent
**Role**: Analyze weather and calculate delays
- **Tools**: OpenWeather API
- **Input**: Destination coordinates
- **Output**: Weather condition, temperature, delay minutes

### 3️⃣ Schedule Advisor Agent
**Role**: Calculate optimal leave time
- **Formula**: Leave Time = Arrival - (Travel + Weather + Buffer)
- **Input**: Travel time, weather delay, buffer, arrival time
- **Output**: Recommended leave time

### 4️⃣ Gemini Explanation Agent
**Role**: Generate natural language guidance
- **Tools**: Google Gemini API
- **Input**: Complete trip data
- **Output**: Route explanation, safety tips, journey guidance

---

## 🔌 External APIs Used

| API | Purpose | Free Tier | Status |
|-----|---------|-----------|--------|
| **Nominatim** | Address geocoding | Unlimited* | ✅ Configured |
| **OpenRouteService** | Route calculation | 40 req/min | ✅ Configured |
| **OpenWeather** | Weather data | 60 calls/min | ✅ Configured |
| **Google Gemini** | AI explanations | 60 req/min | ✅ Configured |

*Nominatim requests: 1 per second, respect rate limits

---

## 📊 Example Usage

### Scenario: Commute to Work

**Input:**
- Start: "Home Address"
- Destination: "Office Address"
- Arrival: "09:00"
- Buffer: "15 minutes"

**Output:**
```
Leave Time: 08:35
Distance: 12.5 km
Travel Time: 35 minutes
Weather: Rainy (Light rain)
Weather Delay: +5 minutes

Calculation:
  Travel time:     35 min
  Weather delay:   +5 min
  Buffer:          +15 min
  Total:           55 minutes before 09:00
  Leave at:        08:05 ✓ (with 30 min extra)

AI Guidance:
Due to rain, traffic may be heavier than normal...
[Full Gemini-generated explanation]
```

---

## 🧪 Testing & Verification

### Run Full Test Suite
```bash
python test_system.py
```

**Tests included**:
1. Environment configuration
2. Location tool (Nominatim)
3. Travel tool (OpenRouteService)
4. Weather tool (OpenWeather)
5. Gemini explanation tool
6. Complete crew workflow

### Expected Results
```
✅ PASS: Environment Configuration
✅ PASS: Location Tool
✅ PASS: Travel Tool
✅ PASS: Weather Tool
✅ PASS: Gemini Tool
✅ PASS: Crew Workflow

Results: 6/6 tests passed
```

---

## 🔑 API Key Configuration

All API keys are pre-configured in `.env`:

```
GEMINI_API_KEY=AIzaSyCuYSX0vJF3dvU-gZL6TtcHwUMVTho8Zas
ORS_API_KEY=eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImZlNzU0OTdiY2JlZTQ3NmI4N2YyOWEzMWZmMDljODg2IiwiaCI6Im11cm11cjY0In0=
WEATHER_API_KEY=cf446da86d5827b48bcb9f7e3167c18a
```

### To Update API Keys

1. Open `.env` file
2. Replace the key values
3. Save and restart app

### Get New Keys

- **Gemini**: https://ai.google.dev
- **OpenRouteService**: https://openrouteservice.org
- **OpenWeather**: https://openweathermap.org

---

## 📚 Documentation Files

| File | Purpose | When to Read |
|------|---------|--------------|
| **README.md** | Full documentation | Want complete info |
| **QUICKSTART.md** | 30-second setup | Want to start now |
| **INSTALLATION.md** | Step-by-step guide | Need detailed help |
| **INDEX.md** | This file | Want overview |

---

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "API Key not configured"
**Solution**: Edit `.env` file and verify keys are present

### Issue: "Address not found"
**Solution**: Use more specific addresses
- ❌ "New York" 
- ✅ "Times Square, New York, USA"

### Issue: Port 8501 already in use
**Solution**: Use different port
```bash
python -m streamlit run app.py --server.port 8502
```

For more issues, see **INSTALLATION.md** troubleshooting section.

---

## 🎓 Learning Resources

### Documentation
- **Streamlit**: https://docs.streamlit.io
- **CrewAI**: https://github.com/joaomdmoura/crewai
- **Google Gemini**: https://ai.google.dev/docs

### API Documentation
- **OpenRouteService**: https://openrouteservice.org/docs
- **OpenWeather**: https://openweathermap.org/api
- **Nominatim**: https://nominatim.org/release-docs

---

## 📈 System Architecture Flow

```
┌─────────────────────────────┐
│   Streamlit User Interface  │
│  (Input locations & time)   │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│   CrewAI Orchestrator       │
│     (crew.py)               │
└──────────────┬──────────────┘
               │
    ┌──────────┼──────────┬────────────┐
    ▼          ▼          ▼            ▼
┌────────┐ ┌────────┐ ┌────────┐ ┌──────────┐
│ Route  │ │Weather │ │Schedule│ │ Gemini   │
│Planner │ │Analyst │ │Advisor │ │Explainer │
└───┬────┘ └───┬────┘ └───┬────┘ └─────┬────┘
    │          │          │            │
    ▼          ▼          ▼            ▼
  Nominatim  OpenWeather Formula    Gemini
  ORS API    Database    Math       API
    │          │          │            │
    └──────────┴──────────┴────────────┘
               │
               ▼
┌─────────────────────────────┐
│   Results Display           │
│  - Leave Time               │
│  - Distance & Travel Time   │
│  - Weather Impact           │
│  - AI Explanation           │
└─────────────────────────────┘
```

---

## ✨ Features Highlight

✅ **Intelligent Route Planning**
- Real travel times from OpenRouteService
- Distance calculation
- GPS coordinate conversion

✅ **Live Weather Integration**
- Current weather conditions
- Temperature-based delays
- Weather impact analysis

✅ **Smart Leave Time Calculation**
- Accounts for travel time
- Adds weather delays
- Includes safety buffer

✅ **AI-Powered Explanations**
- Route recommendations
- Safety tips
- Journey guidance
- Weather precautions

✅ **Beautiful Web Interface**
- Streamlit UI
- Real-time results
- Professional design

---

## 🎯 Next Steps

1. **Install**: Follow [INSTALLATION.md](INSTALLATION.md)
2. **Run**: `python -m streamlit run app.py`
3. **Test**: `python test_system.py`
4. **Customize**: Modify agents in `agents/` folder
5. **Explore**: Try different locations and times

---

## 📞 Support & Help

### Quick Help
- **Won't start?** → Check [INSTALLATION.md](INSTALLATION.md)
- **Need quick start?** → See [QUICKSTART.md](QUICKSTART.md)
- **Full info?** → Read [README.md](README.md)
- **Tests failing?** → Run `python test_system.py`

### Common Issues
| Problem | Solution |
|---------|----------|
| Module not found | `pip install -r requirements.txt` |
| API key error | Check `.env` file configuration |
| Address not found | Use more specific address |
| Port in use | Use `--server.port 8502` |
| Slow response | Check internet connection |

---

## 🚀 You're All Set!

Your AI Time-To-Leave Agent is ready to use:

```bash
python -m streamlit run app.py
```

**Enjoy perfectly timed journeys! 🚗✨**

---

**Version**: 1.0.0  
**Last Updated**: November 2025  
**Status**: ✅ Fully Functional and Tested
