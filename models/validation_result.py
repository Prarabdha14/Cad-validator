from dataclasses import dataclass
from typing import List
from .violation import Violation

@dataclass
class ValidationResult:
    """Contains the summary of the validation run."""
    violations: List[Violation]
    overall_risk: float = 0.0
