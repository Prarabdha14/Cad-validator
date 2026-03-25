def resolve_conflicts(validation_result):
    """If risk is very high, simulate escalation/severity tags."""
    for v in validation_result.violations:
        if v.risk_score > 0.5:
            # High risk tag or mock flag triggers here or triggers email
            pass
    return validation_result
