import os
import sys
from uac_api import UniversalController

# Configuration — loaded from environment variables, never hardcoded
UAC_URL = os.environ.get("UAC_URL", "https://atlantatraining.stonebranchdev.cloud/")
UAC_TOKEN = os.environ.get("UAC_TOKEN")

if not UAC_TOKEN:
    sys.exit("Error: UAC_TOKEN environment variable not set. Run: export UAC_TOKEN=your-token-here")

def connect():
    """Connect to UAC controller and verify the connection works."""
    try:
        uac = UniversalController(UAC_URL, token=UAC_TOKEN)
        print(f"Connecting to {UAC_URL}...")
        # Make a real call to confirm auth works
        uac.tasks.list_tasks()
        print("Connected successfully.")
        return uac
    except Exception as e:
        sys.exit(f"Connection failed: {e}")

if __name__ == "__main__":
    uac = connect()