import os
from datetime import timedelta
# Comma-separated list of senseBox IDs
SENSEBOX_IDS = os.getenv("SENSEBOX_IDS", "").split(",")
# Maximum age for data in seconds (1 hour)
MAX_AGE_SECONDS = int(os.getenv("MAX_AGE_SECONDS", str(3600)))
OPEN_SENSEMAP_BASE = os.getenv("OPEN_SENSEMAP_BASE", "https://api.opensensemap.org")
