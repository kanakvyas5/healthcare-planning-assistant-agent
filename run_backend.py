"""
Backend launcher for Healthcare Planning Assistant API
"""

import subprocess
import sys
import os

def main():
    """Launch the FastAPI backend server"""
    print("🚀 Starting Healthcare Planning Assistant Backend...")
    print("📍 API will be available at: http://localhost:8001")
    print("📚 API Documentation: http://localhost:8001/docs")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Check if we're in the right directory
        if not os.path.exists("api/main.py"):
            print("❌ Error: api/main.py not found. Please run from the project directory.")
            return
        
        # Change to api directory
        os.chdir("api")
        
        # Install dependencies if needed
        if not os.path.exists("node_modules"):  # This is for Node.js, we need Python check
            print("📦 Installing backend dependencies...")
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        
        # Start FastAPI server
        subprocess.run([sys.executable, "main.py"])
        
    except KeyboardInterrupt:
        print("\n👋 Backend server stopped by user")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")

if __name__ == "__main__":
    main()
