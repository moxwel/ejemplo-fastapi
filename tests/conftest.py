from pathlib import Path
import sys

# configuracion de pytest
# ajustar el root de la aplicacion para que pytest pueda encontrar los modulos correctamente
PROJECT_ROOT = Path(__file__).resolve().parents[1]
root_path = str(PROJECT_ROOT)

if root_path not in sys.path:
    sys.path.insert(0, root_path)