# 🚀 QUICK START GUIDE

## 30 Seconds Setup

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Verify .env File
The `.env` file already has API keys configured. You can verify:
```bash
cat .env
```

You should see:
```
GEMINI_API_KEY=AIzaSyCuYSX0vJF3dvU-gZL6TtcHwUMVTho8Zas
ORS_API_KEY=eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImZlNzU0OTdiY2JlZTQ3NmI4N2YyOWEzMWZmMDljODg2IiwiaCI6Im11cm11cjY0In0=
WEATHER_API_KEY=cf446da86d5827b48bcb9f7e3167c18a
```

### 3️⃣ Run the Application
```bash
python -m streamlit run app.py
```

That's it! 🎉

---

## What Happens Next?

Your browser will open to `http://localhost:8501`

You'll see the **AI Time-To-Leave Agent** interface with:
- 📍 Location inputs
- ⏰ Time and buffer settings
- 🚀 Calculate button
- 📊 Results dashboard

---

## 🎯 Try It Out

### Example Journey:
1. **Start Location**: "Times Square, New York"
2. **Destination**: "Central Park, New York"
3. **Arrival Time**: "09:00"
4. **Buffer Time**: "15" minutes
5. **Click**: "Calculate Leave Time"

### Expected Output:
- ✅ Leave Time: ~08:10
- 📏 Distance: ~3.5 km
- ⏱️ Travel Time: ~30 minutes
- 🌤️ Weather: Current conditions + delay
- 🤖 AI Explanation: Full guidance from Gemini

---

## 🔧 Troubleshooting

### ModuleNotFoundError
```bash
pip install -r requirements.txt
```

### API Key Issues
1. Edit `.env` file
2. Verify all keys are present
3. Check for typos or extra spaces

### Port Already in Use
```bash
python -m streamlit run app.py --server.port 8502
```

### Address Not Found
- Use more specific addresses
- Include city and country
- Example: "123 Main St, New York, USA"

---

## 📚 Project Structure

```
d:\AI Time-To-Leave Agent\
├── app.py                  ← Main Streamlit app (run this)
├── crew.py                 ← CrewAI orchestration
├── requirements.txt        ← Python dependencies
├── .env                    ← API keys (already configured)
├── README.md              ← Full documentation
├── QUICKSTART.md          ← This file
│
├── agents/
│   ├── route_agent.py
│   ├── weather_agent.py
│   ├── schedule_agent.py
│   └── explanation_agent.py
│
└── tools/
    ├── location_tool.py
    ├── travel_tool.py
    ├── weather_tool.py
    └── explain_tool.py
```

---

## 🌊 System Flow

```
User Input (Streamlit UI)
        ↓
    crew.py (Main Orchestrator)
        ↓
    [4 Sequential Steps]
        ↓
    Step 1: Route Planner
    - Get GPS coordinates
    - Calculate distance & travel time
        ↓
    Step 2: Weather Analyst
    - Get weather conditions
    - Calculate weather delay
        ↓
    Step 3: Schedule Advisor
    - Calculate: Leave Time = Arrival - (Travel + Weather + Buffer)
        ↓
    Step 4: Gemini Explanation Agent
    - Generate natural language guidance
        ↓
    Display Results (Streamlit UI)
```

---

## 💡 Pro Tips

### 1. Using Local Addresses
- Good: "Manhattan, New York, USA"
- Good: "42 Rue de la Paix, Paris, France"
- Bad: "New York"

### 2. Time Format
- Always use 24-hour format: "14:30" (not "2:30 PM")

### 3. Buffer Time Recommendations
- Short urban trip: 10-15 minutes
- Medium trip: 15-25 minutes
- Long trip: 30-60 minutes
- Heavy traffic expected: 45+ minutes

### 4. Weather Delays
```
Clear/Sunny     → 0 minutes
Cloudy          → 2 minutes
Mist            → 3 minutes
Fog             → 5 minutes
Rain            → 8 minutes
Snow            → 12 minutes
Thunderstorm    → 15 minutes
```

---

## 🔐 API Keys Reference

All API keys are pre-configured in `.env`. Here's where to get them if you need to replace them:

| API | URL | Free Tier |
|-----|-----|-----------|
| Gemini | https://ai.google.dev | 60 requests/minute |
| OpenRouteService | https://openrouteservice.org | 40 requests/minute |
| OpenWeather | https://openweathermap.org | 60 calls/minute |

---

## ❓ FAQ

**Q: Can I use other location services?**
A: Yes! Modify `tools/location_tool.py` to use Google Maps, Mapbox, or other services.

**Q: What if I don't want to use Gemini?**
A: Remove `explain_tool.py` integration or use a different LLM (Claude, GPT, etc).

**Q: Can I add public transportation?**
A: Yes! Integrate OpenRouteService's public transit APIs.

**Q: Does it work offline?**
A: No, it requires internet for all API calls.

**Q: Can I run this on a server?**
A: Yes! Deploy with Streamlit Cloud, Heroku, or any Python server.

---

## 🎓 Learning Resources

- **Streamlit**: https://docs.streamlit.io
- **CrewAI**: https://github.com/joaomdmoura/crewai
- **Gemini API**: https://ai.google.dev/docs
- **OpenRouteService**: https://openrouteservice.org/docs

---

## 🐛 Found a Bug?

1. Check the troubleshooting section above
2. Verify .env file configuration
3. Check API quota limits
4. Try with different addresses
5. Review error messages in terminal

---

## 🚀 Ready to Go!

You now have a fully functional AI-powered journey planning system!

**Next step**: Run `python -m streamlit run app.py` and explore! 🎉

Happy traveling! 🚗✨
