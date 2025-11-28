import subprocess
import sys
import os
import webbrowser
import time
import threading

def open_browser():
    """Open the browser after a short delay to ensure the app has started"""
    time.sleep(3)  # Wait for the app to start
    webbrowser.open("http://localhost:8505")

def main():
    print("Starting AI Content Creator...")
    print("This window will close automatically once the app is running.")
    print("To stop the app, find the 'python' process in Task Manager and end it.")
    
    # Change to the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Start the browser opening in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run the Streamlit app
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8505",
            "--browser.gatherUsageStats", "false"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"Error starting app: {e}")

if __name__ == "__main__":
    main()