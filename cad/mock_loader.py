import json
import os

def load_cad_data(filepath="data/mock_cad.json"):
    """Loads CAD geometry simulated values from JSON."""
    if not os.path.exists(filepath):
         return {}
    with open(filepath, 'r') as f:
        return json.load(f)
