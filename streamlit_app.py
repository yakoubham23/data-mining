import sys
import runpy
from pathlib import Path

# Set directory paths
root_dir = Path(__file__).resolve().parent
projet_fd_dir = root_dir / "projet_fd"

# Add projet_fd to Python path so local modules (algorithms, atelier, charts, etc.) are found
if str(projet_fd_dir) not in sys.path:
    sys.path.insert(0, str(projet_fd_dir))

# Run the main Streamlit application
runpy.run_path(str(projet_fd_dir / "app.py"), run_name="__main__")
