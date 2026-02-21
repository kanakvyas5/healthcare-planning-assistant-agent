"""
Frontend launcher for Healthcare Planning Assistant
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit frontend"""
    print("🖥️  Starting Healthcare Planning Assistant Frontend...")
    print("🌐 Frontend will be available at: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Check if we're in the right directory
        if not os.path.exists("frontend/streamlit_app.py"):
            print("❌ Error: frontend/streamlit_app.py not found. Please run from the project directory.")
            return
        
        # Change to frontend directory
        os.chdir("frontend")
        
        # Install dependencies if needed
        print("📦 Checking frontend dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        
        # Start Streamlit server
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py", "--server.port", "8501"])
        
    except KeyboardInterrupt:
        print("\n👋 Frontend server stopped by user")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")

if __name__ == "__main__":
    main()
