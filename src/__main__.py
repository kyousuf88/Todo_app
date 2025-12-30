"""Entry point for running the todo application with 'python -m src'."""

import sys
from pathlib import Path

# Add parent directory to path for imports
parent = Path(__file__).parent.parent
sys.path.insert(0, str(parent))

from src.main import main

if __name__ == "__main__":
    sys.exit(main())
