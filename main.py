import os
import sys
from uac_api import UniversalController

# Configuration — loaded from environment variables, never hardcoded
UAC_URL = os.environ.get("UAC_URL", "https://atlantacyclic.stonebranchdev.cloud/")
UAC_TOKEN = os.environ.get("UAC_TOKEN")

if not UAC_TOKEN:
    sys.exit("Error: UAC_TOKEN environment variable not set. Run: export UAC_TOKEN=your-token-here")