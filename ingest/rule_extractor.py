import json
import os
from models.rule import Rule

def extract_rules(filepath="data/mock_rules.json"):
    """Reads rules from the mock JSON database."""
    if not os.path.exists(filepath):
        return []
        
    with open(filepath, 'r') as f:
        data = json.load(f)
        rules = []
        for r in data.get("rules", []):
            rules.append(Rule(
                feature=r.get("feature"),
                min_value=r.get("min"),
                max_value=r.get("max"),
                standard=r.get("standard", "")
            ))
        return rules
