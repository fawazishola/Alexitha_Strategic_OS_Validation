"""Fairness constraints for scheduler decisions."""

from dataclasses import dataclass


@dataclass
class FairnessConstraints:
    """Placeholder fairness checker."""

    def validate(self, allocation: dict) -> bool:
        return True
