import os
import sys

# Ensure current directory is in PYTHONPATH for submodule imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ingest.rule_extractor import extract_rules
from cad.feature_extractor import extract_features
from validate.rule_engine import validate_features
from validate.risk_model import calculate_risk
from validate.conflict_resolver import resolve_conflicts
from output.console_reporter import report_console
from output.json_reporter import report_json

def setup():
    """Defensive check to create directories and defaults if missing."""
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

def main():
    setup()
    
    print("\n🚀 [System] Starting CAD Validator Rule Engine Demonstration...")
    
    # 1. Ingest Rules
    print("📥 [Ingest] Loading design rules from data/mock_rules.json...")
    rules = extract_rules()
    for r in rules:
        print(f"   └─ Found Rule: Feature={r.feature}, Min={r.min_value}mm, Standard={r.standard}")
        
    # 2. Extract Features from CAD
    print("\n📐 [CAD] Extracting geometric feature sizes from mock_cad.json...")
    features = extract_features()
    for f in features:
        print(f"   └─ Extracted: {f.name} = {f.value}mm")
        
    # 3. Validate
    print("\n⚙️  [Validate] Running validation checks against mock rules...")
    result = validate_features(features, rules)
    
    # 4. Apply Risk Model and Conflicts
    for v in result.violations:
        calculate_risk(v)
    result = resolve_conflicts(result)
    
    # 5. Output Reporting
    report_console(result)
    report_json(result)
    print("💾 [Output] Full results saved to output/report.json")

if __name__ == "__main__":
    main()
