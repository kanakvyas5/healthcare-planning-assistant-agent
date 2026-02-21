"""
Workflow backend launcher for Healthcare Planning Assistant
"""

import subprocess
import sys
import os

def main():
    """Launch the workflow backend server"""
    print("🚀 Starting Healthcare Workflow Backend...")
    print("📍 API will be available at: http://localhost:8003")
    print("📚 API Documentation: http://localhost:8003/docs")
    print("🔥 This implements the complete healthcare workflow process")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Check if we're in the right directory
        if not os.path.exists("api/workflow_api.py"):
            print("❌ Error: api/workflow_api.py not found. Please run from the project directory.")
            return
        
        # Change to api directory
        os.chdir("api")
        
        # Start workflow API server
        subprocess.run([sys.executable, "workflow_api.py"])
        
    except KeyboardInterrupt:
        print("\n👋 Workflow backend server stopped by user")
    except Exception as e:
        print(f"❌ Error starting workflow backend: {e}")

if __name__ == "__main__":
    main()
