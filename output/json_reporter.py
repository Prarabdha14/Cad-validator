import json
import os

def report_json(validation_result, filepath="output/report.json"):
    """Saves structured output to a JSON reporting file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    data = {
        "status": "COMPLETED",
        "compliance_summary": {
            "total_violations": len(validation_result.violations),
        },
        "violations": []
    }
    
    for v in validation_result.violations:
         data["violations"].append({
             "feature": v.feature,
             "value": v.current_value,
             "limit": v.rule_value,
             "standard": v.standard,
             "fix": v.fix_suggestion,
             "risk_score": round(v.risk_score, 2)
         })
         
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)
