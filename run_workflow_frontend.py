"""
Workflow frontend launcher for Healthcare Planning Assistant
"""

import subprocess
import sys
import os

def main():
    """Launch the workflow frontend with complete process"""
    print("🖥️  Starting Healthcare Workflow Frontend...")
    print("🌐 Frontend will be available at: http://localhost:8505")
    print("🔥 This implements the complete healthcare workflow process")
    print("📋 Steps: Authentication → Data Collection → AI Processing → Recommendations → Follow-up")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Check if we're in the right directory
        if not os.path.exists("frontend/workflow_app.py"):
            print("❌ Error: frontend/workflow_app.py not found. Please run from the project directory.")
            return
        
        # Change to frontend directory
        os.chdir("frontend")
        
        # Start Streamlit server with workflow app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "workflow_app.py", "--server.port", "8505"])
        
    except KeyboardInterrupt:
        print("\n👋 Workflow frontend server stopped by user")
    except Exception as e:
        print(f"❌ Error starting workflow frontend: {e}")

if __name__ == "__main__":
    main()
