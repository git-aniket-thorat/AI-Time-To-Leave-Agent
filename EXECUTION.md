# 🎯 EXECUTION GUIDE - How to Run AI Time-To-Leave Agent

## ⚡ 30-Second Quick Start

### Windows
```powershell
cd "d:\AI Time-To-Leave Agent"
.\run.bat
```

### macOS/Linux
```bash
cd /path/to/AI\ Time-To-Leave\ Agent
chmod +x run.sh
./run.sh
```

**That's it!** The app will open automatically in your browser at `http://localhost:8501`

---

## 📖 Step-by-Step Execution

### Option 1: Using Quick Start Script (Recommended)

#### Windows
1. Navigate to project folder
2. Double-click `run.bat`
3. Wait for Streamlit to start
4. Browser opens automatically

#### macOS/Linux
1. Open Terminal
2. Navigate to project folder
3. Run: `chmod +x run.sh && ./run.sh`
4. Browser opens automatically

### Option 2: Manual Execution

#### Windows PowerShell
```powershell
# 1. Navigate to project
cd "d:\AI Time-To-Leave Agent"

# 2. Create/activate virtual environment (first time only)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Install dependencies (first time only)
pip install -r requirements.txt

# 4. Run tests (optional but recommended)
python test_system.py

# 5. Start the app
python -m streamlit run app.py
```

#### macOS/Linux Terminal
```bash
# 1. Navigate to project
cd /path/to/AI\ Time-To-Leave\ Agent

# 2. Create/activate virtual environment (first time only)
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies (first time only)
pip install -r requirements.txt

# 4. Run tests (optional but recommended)
python test_system.py

# 5. Start the app
python -m streamlit run app.py
```

---

## ✅ Verification Steps

### Before Running

```bash
# 1. Check Python installation
python --version
# Output: Python 3.8.0 or higher ✓

# 2. Check if project files exist
ls *.py *.txt .env agents/ tools/
# Output: Should list all files and directories ✓

# 3. Check API keys
cat .env
# Output: Should show GEMINI_API_KEY, ORS_API_KEY, WEATHER_API_KEY ✓
```

### After Starting

1. ✅ Browser opens to `http://localhost:8501`
2. ✅ Page title shows "🚗 AI Time-To-Leave Agent"
3. ✅ Input fields appear: Start Location, Destination, Arrival Time, Buffer
4. ✅ Calculate button is clickable
5. ✅ Tabs show: "Journey Planner", "How It Works", "About"

---

## 🎮 Using the Application

### Step 1: Enter Locations

```
Start Location:  Times Square, New York
Destination:     Central Park, New York
```

**Tip**: Be specific with location names. Include city and country for best results.

### Step 2: Set Time and Buffer

```
Arrival Time:    09:00 (use time picker)
Buffer Time:     15 minutes (use slider)
```

### Step 3: Click Calculate

Click the **"🚀 Calculate Leave Time"** button

### Step 4: Review Results

The system will show:

**Top Metrics**:
- 🚀 Leave Time
- ⏱️ Travel Time
- 📏 Distance
- 🌤️ Weather Delay

**Detailed Information**:
- Route Information (From, To, Distance, Travel Time)
- Weather Information (Condition, Description, Temperature, Delay)
- Leave Time Calculation (Breakdown of all time components)
- AI-Powered Guidance (Gemini-generated explanation)

---

## 🔄 Complete Workflow

```
┌─────────────────────────────────────┐
│  1. ENTER LOCATIONS                 │
│     "Times Square" → "Central Park" │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│  2. SET ARRIVAL TIME & BUFFER       │
│     09:00, 15 minutes buffer        │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│  3. CLICK "CALCULATE LEAVE TIME"    │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│  4. SYSTEM PROCESSES (3-5 seconds)  │
│  ├─ Geocode locations               │
│  ├─ Get travel time                 │
│  ├─ Fetch weather                   │
│  ├─ Calculate leave time            │
│  └─ Generate AI explanation         │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│  5. VIEW RESULTS                    │
│  ├─ Leave Time: 08:15               │
│  ├─ Distance: 3.5 km                │
│  ├─ Travel Time: 30 min             │
│  ├─ Weather Impact: +5 min          │
│  └─ AI Guidance: [Full explanation] │
└─────────────────────────────────────┘
```

---

## 📊 Understanding Results

### Leave Time Calculation

The system uses this formula:

```
Leave Time = Arrival Time - (Travel Time + Weather Delay + Buffer)
```

### Example Breakdown

```
Arrival Time:       09:00
Travel Time:       -30 min
Weather Delay:     -5 min  (rain)
Buffer:            -15 min
─────────────────────────
Leave Time:         08:10
```

**Meaning**: Leave at 08:10 to arrive by 09:00 safely

### Weather Delay Reference

| Condition | Delay |
|-----------|-------|
| ☀️ Clear/Sunny | 0 min |
| ☁️ Cloudy | 2 min |
| 🌫️ Mist | 3 min |
| 🌧️ Fog | 5 min |
| 🌧️ Rain | 8 min |
| ❄️ Snow | 12 min |
| ⛈️ Thunderstorm | 15 min |

---

## 🧪 Testing the System

### Quick Test

```bash
python test_system.py
```

**Output should show**:
```
✅ PASS: Environment Configuration
✅ PASS: Location Tool
✅ PASS: Travel Tool
✅ PASS: Weather Tool
✅ PASS: Gemini Tool
✅ PASS: Crew Workflow

Results: 6/6 tests passed
```

### Manual Testing

1. **Test Location Tool**:
   ```python
   from tools.location_tool import location_tool
   coords = location_tool.get_coordinates("Eiffel Tower, Paris")
   print(coords)
   ```

2. **Test Travel Tool**:
   ```python
   from tools.travel_tool import travel_tool
   info = travel_tool.get_travel_info(48.8566, 2.3522, 48.8584, 2.2945)
   print(info)
   ```

3. **Test Weather Tool**:
   ```python
   from tools.weather_tool import weather_tool
   weather = weather_tool.get_weather(48.8566, 2.3522)
   print(weather)
   ```

---

## 🆘 Troubleshooting Execution

### Issue: Streamlit won't start

**Error**: `command not found: streamlit`

**Solution**:
```bash
# Ensure virtual environment is activated
# Windows
.\venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate

# Then reinstall
pip install streamlit
```

### Issue: "Address not found" error

**Problem**: Location geocoding fails

**Solution**:
- Use more specific addresses
- Include city and country
- Example: "42 Rue de la Paix, Paris, France"

### Issue: API calls timing out

**Problem**: Slow network or API unavailable

**Solution**:
- Check internet connection
- Verify API keys are valid
- Wait a moment and try again
- Check API status pages:
  - https://status.openweather.com
  - https://openrouteservice.org/status

### Issue: "Port 8501 already in use"

**Error**: `Address already in use`

**Solution**:
```bash
# Use different port
python -m streamlit run app.py --server.port 8502
```

### Issue: Virtual environment not activating

**Windows Problem**: PowerShell execution policy

**Solution**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

---

## ⚙️ Advanced Configuration

### Change Default Port

```bash
python -m streamlit run app.py --server.port 8000
```

### Run in Production Mode

```bash
python -m streamlit run app.py --logger.level=error
```

### Disable Browser Auto-Open

```bash
python -m streamlit run app.py --client.showErrorDetails=false
```

### Run on Specific Interface

```bash
python -m streamlit run app.py --server.address=0.0.0.0
```

---

## 📈 Performance Optimization

### For Faster Results

1. **Reduce API calls**:
   - Cache results between runs
   - Batch multiple requests

2. **Optimize network**:
   - Use stable internet connection
   - Close bandwidth-heavy apps

3. **Better addresses**:
   - Specific addresses load faster
   - Use coordinates if known

### Typical Response Times

| Operation | Time |
|-----------|------|
| Geocoding | 0.5-1s |
| Travel calculation | 0.5-1s |
| Weather fetch | 0.5-1s |
| Gemini explanation | 2-3s |
| **Total** | **3-6s** |

---

## 🔐 Security Notes

### API Keys
- ✅ Keys are in `.env` (not tracked in git)
- ✅ Never commit `.env` to version control
- ✅ Rotate keys periodically

### Data Privacy
- ✅ Locations sent to APIs (necessary for calculation)
- ✅ No data stored locally beyond session
- ✅ No analytics or tracking

### Safe Practice
```bash
# Never do this:
# python -m streamlit run app.py --logger.level=debug > log.txt
# (May expose API keys in logs)

# Instead:
python -m streamlit run app.py 2>&1 | grep -v "API"
```

---

## 📊 System Resources

### Typical Usage

| Resource | Usage |
|----------|-------|
| **CPU** | 5-15% (brief spikes during calculation) |
| **RAM** | 200-400 MB |
| **Disk** | ~500 MB (including dependencies) |
| **Network** | ~50-100 KB per calculation |

### Requirements

- **Minimum**: 1 GB RAM, 500 MB disk
- **Recommended**: 4 GB RAM, 1 GB disk
- **Internet**: Broadband (1+ Mbps)

---

## ✨ Tips for Best Results

1. **Be specific with addresses**:
   - ✅ "Broadway & 42nd St, Manhattan, New York, USA"
   - ❌ "New York"

2. **Use 24-hour time format**:
   - ✅ "14:30"
   - ❌ "2:30 PM"

3. **Set reasonable buffer times**:
   - Urban commute: 10-15 min
   - Highway drive: 20-30 min
   - Long trip: 30-60 min

4. **Check weather before trusting delay**:
   - System uses real-time data
   - Weather can change rapidly

5. **Account for peak hours**:
   - Morning rush (7-9 AM)
   - Evening rush (5-7 PM)
   - May need extra buffer

---

## 🎓 Learning While Using

### Explore the Code

1. **Route calculation**: `agents/route_agent.py`
2. **Weather analysis**: `agents/weather_agent.py`
3. **Time calculation**: `agents/schedule_agent.py`
4. **AI explanations**: `agents/explanation_agent.py`

### Modify Behavior

1. Change weather delays: `tools/weather_tool.py`
2. Add new APIs: Create new tool in `tools/`
3. Modify UI: Edit `app.py`
4. Adjust workflow: Modify `crew.py`

---

## 🚀 Next Steps After Running

1. **Try different locations**: Test various routes
2. **Experiment with times**: See how changes affect leave time
3. **Review AI explanations**: Understand system reasoning
4. **Read source code**: Learn the implementation
5. **Customize**: Modify agents for your needs

---

## 📞 Quick Reference

### Important Files
| File | Purpose |
|------|---------|
| `app.py` | Main UI |
| `crew.py` | Orchestration |
| `.env` | API keys |
| `requirements.txt` | Dependencies |

### Key Commands
```bash
python -m streamlit run app.py     # Start app
python test_system.py               # Run tests
pip install -r requirements.txt     # Install deps
cat .env                           # View config
```

### Important URLs
- **App**: http://localhost:8501
- **Streamlit**: https://docs.streamlit.io
- **CrewAI**: https://github.com/joaomdmoura/crewai

---

**Ready to run?** Start with: `python -m streamlit run app.py` 🚗✨
