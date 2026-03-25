from dataclasses import dataclass

@dataclass
class Feature:
    """Represents a geometric feature extracted from CAD."""
    name: str
    value: float
