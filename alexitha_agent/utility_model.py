"""Utility model for Alexitha."""

from dataclasses import dataclass


@dataclass
class UtilityModel:
    """Placeholder utility model used by the agent scaffold."""

    def score(self, context: dict) -> float:
        return 0.0
