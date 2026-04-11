import os
import sys

# Define root directory to resolve backend imports cleanly
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(ROOT_DIR, "backend")

# Insert backend directory so modules like 'database', 'models' work transparently
sys.path.insert(0, BACKEND_DIR)
sys.path.insert(0, ROOT_DIR)

# Expose the FastAPI app at the top-level so Vercel can detect it
from main import app
