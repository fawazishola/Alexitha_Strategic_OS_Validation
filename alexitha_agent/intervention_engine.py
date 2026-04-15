"""Intervention engine for welfare-preserving actions."""

from dataclasses import dataclass


@dataclass
class InterventionEngine:
    """Placeholder intervention engine."""

    def evaluate(self, context: dict) -> dict:
        return {"intervene": False, "context": context}
