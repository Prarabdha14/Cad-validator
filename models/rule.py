from dataclasses import dataclass

@dataclass
class Rule:
    """Represents a design rule extracted from standards."""
    feature: str
    min_value: float = None
    max_value: float = None
    standard: str = ""
