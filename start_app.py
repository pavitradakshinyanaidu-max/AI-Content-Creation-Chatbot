import subprocess
import sys
import os
import socket

def get_ip_address():
    """Get the local IP address"""
    try:
        # Connect to a remote server to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def main():
    print("Starting AI Content Creator...")
    print("=" * 40)
    
    # Get the local IP address
    local_ip = get_ip_address()
    
    print(f"App will be accessible at:")
    print(f"  Local: http://localhost:8505")
    print(f"  Network: http://{local_ip}:8505")
    print("\nTo stop the app, close this window or press Ctrl+C")
    print("=" * 40)
    
    # Change to the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Run the Streamlit app
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8505"
        ])
    except KeyboardInterrupt:
        print("\nApp stopped by user")
    except Exception as e:
        print(f"Error starting app: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()