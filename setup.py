"""Quick setup script for AI Time-To-Leave Agent"""
import os
import subprocess
import sys
from pathlib import Path


def run_command(cmd, description):
    """Run a command and display results"""
    print(f"\n{'='*60}")
    print(f"▶️  {description}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed successfully")
            return True
        else:
            print(f"❌ {description} failed")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def main():
    """Main setup function"""
    print("\n" + "="*60)
    print("🚗 AI TIME-TO-LEAVE AGENT - SETUP")
    print("="*60)
    
    project_dir = Path(__file__).parent
    print(f"\n📁 Project directory: {project_dir}")
    
    # Check if venv exists
    venv_path = project_dir / "venv"
    
    if not venv_path.exists():
        print("\n⚠️  Virtual environment not found")
        print("▶️  Creating virtual environment...")
        run_command(f"{sys.executable} -m venv venv", "Create virtual environment")
    else:
        print("\n✅ Virtual environment already exists")
    
    # Determine pip command based on OS
    if sys.platform == "win32":
        pip_cmd = str(venv_path / "Scripts" / "pip.exe")
        python_cmd = str(venv_path / "Scripts" / "python.exe")
    else:
        pip_cmd = str(venv_path / "bin" / "pip")
        python_cmd = str(venv_path / "bin" / "python")
    
    # Install requirements
    print("\n📦 Installing dependencies...")
    requirements_file = project_dir / "requirements.txt"
    
    if requirements_file.exists():
        run_command(f"{pip_cmd} install -r {requirements_file}", "Install packages")
    else:
        print("❌ requirements.txt not found")
        return False
    
    # Check .env file
    print("\n🔑 Checking API configuration...")
    env_file = project_dir / ".env"
    
    if env_file.exists():
        with open(env_file, 'r') as f:
            content = f.read()
            gemini = "GEMINI_API_KEY" in content
            ors = "ORS_API_KEY" in content
            weather = "WEATHER_API_KEY" in content
        
        print(f"{'✅' if gemini else '❌'} GEMINI_API_KEY: {'configured' if gemini else 'missing'}")
        print(f"{'✅' if ors else '❌'} ORS_API_KEY: {'configured' if ors else 'missing'}")
        print(f"{'✅' if weather else '❌'} WEATHER_API_KEY: {'configured' if weather else 'missing'}")
        
        if not (gemini and ors and weather):
            print("\n⚠️  Some API keys are missing. Update .env file with your API keys:")
            print("   - GEMINI_API_KEY from https://ai.google.dev")
            print("   - ORS_API_KEY from https://openrouteservice.org")
            print("   - WEATHER_API_KEY from https://openweathermap.org")
    else:
        print("❌ .env file not found")
    
    # Final instructions
    print("\n" + "="*60)
    print("✅ SETUP COMPLETE!")
    print("="*60)
    
    print("\n🚀 To start the application, run:")
    if sys.platform == "win32":
        print(f"   .\\venv\\Scripts\\activate")
    else:
        print(f"   source venv/bin/activate")
    
    print(f"   python -m streamlit run app.py")
    
    print("\n📖 For more information, see README.md")
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
