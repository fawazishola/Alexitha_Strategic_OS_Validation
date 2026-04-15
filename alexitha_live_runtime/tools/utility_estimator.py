"""Utility estimation utilities."""

from dataclasses import dataclass


@dataclass
class UtilityEstimator:
    def estimate(self, state: dict) -> float:
        return 0.0
