"""Equilibrium solving primitives."""

from dataclasses import dataclass
from typing import Any


@dataclass
class EquilibriumSolver:
    """Placeholder equilibrium solver."""

    def solve(self, game: Any) -> dict:
        return {"equilibrium": "uncomputed", "game": game}
