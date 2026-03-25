from models.feature import Feature
from .mock_loader import load_cad_data

def extract_features():
    """Converts raw CAD data to Feature dataclasses."""
    data = load_cad_data()
    return [Feature(name=k, value=v) for k, v in data.items()]
