# 📖 INSTALLATION GUIDE

Complete step-by-step guide to install and run AI Time-To-Leave Agent.

## 📋 System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **RAM**: Minimum 2GB (4GB+ recommended)
- **Internet**: Required (for all APIs)

## 🔧 Installation Steps

### Step 1: Prerequisites

#### Windows
1. Download Python 3.10+ from https://www.python.org/downloads/
2. During installation, **CHECK** "Add Python to PATH"
3. Open PowerShell and verify:
   ```powershell
   python --version
   ```

#### macOS
```bash
# Using Homebrew (recommended)
brew install python@3.10

# Verify
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.10 python3-pip python3-venv

# Verify
python3 --version
```

### Step 2: Navigate to Project Directory

#### Windows
```powershell
cd "d:\AI Time-To-Leave Agent"
```

#### macOS/Linux
```bash
cd /path/to/AI\ Time-To-Leave\ Agent
```

### Step 3: Create Virtual Environment

A virtual environment isolates project dependencies.

#### Windows
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

**Note**: Your command prompt should now show `(venv)` at the beginning.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- streamlit (UI framework)
- google-generativeai (Gemini API)
- crewai (AI orchestration)
- python-dotenv (Environment variables)
- requests (HTTP library)

**Installation time**: 2-5 minutes depending on internet speed

### Step 5: Verify API Keys

The `.env` file should already have API keys. Verify:

```bash
# Windows
Get-Content .env

# macOS/Linux
cat .env
```

You should see:
```
GEMINI_API_KEY=AIzaSyCuYSX0vJF3dvU-gZL6TtcHwUMVTho8Zas
ORS_API_KEY=eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImZlNzU0OTdiY2JlZTQ3NmI4N2YyOWEzMWZmMDljODg2IiwiaCI6Im11cm11cjY0In0=
WEATHER_API_KEY=cf446da86d5827b48bcb9f7e3167c18a
```

### Step 6: Test Installation

Run the test suite to verify everything works:

```bash
python test_system.py
```

Expected output:
```
✅ Environment Configuration: Verified
✅ Location Tool: Working
✅ Travel Tool: Working
✅ Weather Tool: Working
✅ Gemini Tool: Working
✅ Crew Workflow: Ready

Results: 6/6 tests passed
✅ All systems ready to go!
```

## 🚀 Running the Application

### Quick Start (Recommended)

#### Windows
```powershell
.\run.bat
```

#### macOS/Linux
```bash
chmod +x run.sh
./run.sh
```

### Manual Start

1. Activate virtual environment (if not already active):
   ```bash
   # Windows
   .\venv\Scripts\Activate.ps1
   
   # macOS/Linux
   source venv/bin/activate
   ```

2. Start Streamlit app:
   ```bash
   python -m streamlit run app.py
   ```

3. Your browser will automatically open to `http://localhost:8501`

## ✅ Verification Checklist

After installation, verify:

- [ ] Python 3.8+ installed: `python --version`
- [ ] Virtual environment created: `venv` folder exists
- [ ] Dependencies installed: `pip list` shows all packages
- [ ] API keys configured: `.env` file has all 3 keys
- [ ] Tests pass: `python test_system.py` shows all ✅
- [ ] App runs: `python -m streamlit run app.py` opens browser
- [ ] UI loads: http://localhost:8501 displays interface

## 🔑 API Key Configuration

All keys are pre-configured. If you need to update them:

1. Open `.env` file in a text editor
2. Replace the values:

```
GEMINI_API_KEY=your_new_key
ORS_API_KEY=your_new_key
WEATHER_API_KEY=your_new_key
```

3. Save and restart the app

### Getting New API Keys

If needed, get fresh API keys from:

| Service | URL | Steps |
|---------|-----|-------|
| **Gemini** | https://ai.google.dev | 1. Sign in with Google 2. Create project 3. Generate API key |
| **OpenRouteService** | https://openrouteservice.org | 1. Sign up 2. Verify email 3. Create API token |
| **OpenWeather** | https://openweathermap.org/api | 1. Sign up 2. Verify email 3. Get API key |

## 🐛 Troubleshooting Installation

### "Python not found" or "python: command not found"

**Windows**: 
- Reinstall Python and CHECK "Add Python to PATH"
- Or use full path: `C:\Users\YourName\AppData\Local\Programs\Python\Python310\python.exe`

**macOS/Linux**:
- Use `python3` instead of `python`
- Or: `sudo ln -s /usr/bin/python3 /usr/bin/python`

### "ModuleNotFoundError" when running app

```bash
# Make sure virtual environment is activated
# Windows
.\venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate

# Then reinstall dependencies
pip install -r requirements.txt
```

### "Permission denied" on run.sh

```bash
chmod +x run.sh
./run.sh
```

### Port 8501 already in use

```bash
# Use a different port
python -m streamlit run app.py --server.port 8502
```

### Virtual environment won't activate

```bash
# Delete and recreate
rm -r venv  # or: rmdir /s venv (Windows)
python -m venv venv

# Then activate
# Windows: .\venv\Scripts\Activate.ps1
# macOS/Linux: source venv/bin/activate
```

## 📊 Verify Successful Installation

Run these commands to verify:

```bash
# Check Python version
python --version

# Check virtual environment
which python  # macOS/Linux
where python  # Windows
# Should show path to venv

# Check packages installed
pip list

# Should include:
# streamlit
# google-generativeai
# crewai
# python-dotenv
# requests
```

## 🎓 Next Steps

1. **Try the demo**: Use example locations in the UI
2. **Read docs**: Check README.md for detailed information
3. **Test APIs**: Run `python test_system.py`
4. **Customize**: Modify agents and tools as needed

## 💻 System Requirements Details

### Minimum
- CPU: 1.5 GHz processor
- RAM: 2 GB
- Disk: 500 MB
- Internet: Broadband

### Recommended
- CPU: 2.5 GHz+ processor
- RAM: 4+ GB
- Disk: 1 GB
- Internet: Broadband (10 Mbps+)

### Tested On
- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Ubuntu 20.04+
- ✅ Python 3.8, 3.9, 3.10, 3.11

## 🆘 Getting Help

If you encounter issues:

1. **Check this guide**: Review the troubleshooting section
2. **Run tests**: `python test_system.py` shows detailed errors
3. **Check logs**: Terminal output often shows the issue
4. **Verify APIs**: Test at: https://api.openweathermap.org/data/2.5/weather?q=london&appid=YOUR_KEY
5. **Check internet**: Make sure you have working internet connection

## ✨ Success Indicators

✅ Installation was successful if:

1. Virtual environment activates without errors
2. All packages install without errors
3. Test suite passes all 6 tests
4. Streamlit app opens in browser
5. UI displays all input fields and buttons
6. You can enter locations and click calculate

## 🎉 Ready to Go!

You now have a fully functional AI Time-To-Leave Agent system!

**Start exploring**: `python -m streamlit run app.py`

---

For more information, see:
- **QUICKSTART.md**: 30-second quick start
- **README.md**: Full documentation
- **test_system.py**: System verification
