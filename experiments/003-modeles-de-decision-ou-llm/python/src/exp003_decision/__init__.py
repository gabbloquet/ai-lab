"""Expérience 003 : modèles de décision ou LLM. Voir le README de l'expérience.

Les règles, le schéma des faits et le golden set vivent dans le domaine droit-consommation, en
modules simples hors paquet : on les rend importables ici.
"""

import sys
from pathlib import Path

DOMAIN_DIR = Path(__file__).resolve().parents[4] / "domains" / "droit-consommation"
if str(DOMAIN_DIR) not in sys.path:
    sys.path.insert(0, str(DOMAIN_DIR))
