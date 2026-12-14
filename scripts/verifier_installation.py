"""Vérifie que l'environnement du cours est prêt.

    uv run python scripts/verifier_installation.py
"""

import importlib
import sys

MODULES = {
    "numpy": "numpy",
    "pandas": "pandas",
    "sklearn": "scikit-learn",
    "rank_bm25": "rank-bm25",
    "pypdf": "pypdf",
    "matplotlib": "matplotlib",
    "jupyterlab": "jupyterlab",
}

ok = True
print(f"Python {sys.version.split()[0]}")
if sys.version_info[:2] != (3, 12):
    print("  ⚠ le cours est prévu pour Python 3.12 (uv s'en occupe normalement)")
for module, paquet in MODULES.items():
    try:
        m = importlib.import_module(module)
        print(f"  ok   {paquet} {getattr(m, '__version__', '')}")
    except ImportError:
        ok = False
        print(f"  MANQUE  {paquet}  →  lancez : uv sync")

print("\nTout est prêt." if ok else "\nIl manque des paquets : lancez « uv sync » à la racine du repo.")
sys.exit(0 if ok else 1)
