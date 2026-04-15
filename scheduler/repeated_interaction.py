"""Repeated interaction model for processes and the scheduler."""

from dataclasses import dataclass


@dataclass
class RepeatedInteractionModel:
    """Placeholder model for repeated interactions."""

    def step(self, state: dict) -> dict:
        return state
