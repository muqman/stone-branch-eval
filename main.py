import os
import sys
import logging
from uac_api import UniversalController

logging.disable(logging.CRITICAL)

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

def get_tasks(uac):
    """Fetch all tasks and retrieve full details for each one."""
    print("\nFetching tasks...\n")
    
    # Step 1: Get the list of all tasks
    summaries = uac.tasks.list_tasks()
    
    if not summaries:
        print("No tasks found.")
        return
    
    # Step 2: For each task, fetch its full details
    for task in summaries:
        task_name = task.get("name")
        
        try:
            # Get full task definition
            details = uac.tasks.get_task(taskname=task_name)
            print("=" * 50)
            print(f"Task Name:   {details.get('name', 'N/A')}")
            print(f"Description: {details.get('summary', 'N/A')}")
            print(f"Agent:       {details.get('agent') or details.get('agentVar', 'N/A')}")
            print(f"Command:     {details.get('command', 'N/A')}")
            print(f"Type:        {details.get('type', 'N/A')}")
            
        except Exception as e:
            print(f"Could not fetch details for task '{task_name}': {e}")
    
    print("=" * 50)

if __name__ == "__main__":
    uac = connect()
    get_tasks(uac)