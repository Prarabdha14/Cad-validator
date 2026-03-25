from models.violation import Violation
from models.validation_result import ValidationResult

def validate_features(features, rules):
    """Compares CAD features against rules and finds violations."""
    violations = []
    
    for feature in features:
        for rule in rules:
            if feature.name.lower() == rule.feature.lower():
                # Check Min
                if rule.min_value is not None and feature.value < rule.min_value:
                    violations.append(Violation(
                        feature=feature.name,
                        rule_value=rule.min_value,
                        current_value=feature.value,
                        standard=rule.standard,
                        fix_suggestion=f"Increase {feature.name} to {rule.min_value}mm"
                    ))
                # Check Max
                elif rule.max_value is not None and feature.value > rule.max_value:
                    violations.append(Violation(
                        feature=feature.name,
                        rule_value=rule.max_value,
                        current_value=feature.value,
                        standard=rule.standard,
                        fix_suggestion=f"Decrease {feature.name} to {rule.max_value}mm"
                    ))
                    
    return ValidationResult(violations=violations)
