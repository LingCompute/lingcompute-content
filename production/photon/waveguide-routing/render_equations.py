"""Keep the original series entry point for existing source references."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from tools.render_equations import generate


if __name__ == "__main__":
    generate(ROOT / "content/photon/03-waveguide-routing")
