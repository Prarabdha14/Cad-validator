from dataclasses import dataclass

@dataclass
class Violation:
    """Represents a rule violation found during validation."""
    feature: str
    rule_value: float
    current_value: float
    standard: str
    fix_suggestion: str
    risk_score: float = 0.0
