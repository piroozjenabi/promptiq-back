import sys
from pathlib import Path

# Add the current directory to Python path so 'app' can be imported
sys.path.insert(0, str(Path(__file__).parent))

from app.main import app

__all__ = ["app"]
