"""Welfare monitoring for scheduler outcomes."""

from dataclasses import dataclass


@dataclass
class WelfareMonitor:
    """Placeholder welfare monitor."""

    def measure(self, state: dict) -> float:
        return 0.0
