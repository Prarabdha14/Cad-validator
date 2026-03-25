def calculate_risk(violation):
    """Simple Risk Metric: 1 - (value / threshold) with safety checks."""
    if violation.rule_value == 0:
        violation.risk_score = 1.0
        return violation
        
    # Standard formula from requirement
    score = abs(1 - (violation.current_value / violation.rule_value))
    violation.risk_score = min(max(score, 0.0), 1.0) # Clamp between 0 and 1
    return violation
