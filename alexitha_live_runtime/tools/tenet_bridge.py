"""Bridge from Tenet artifacts to runtime tools."""

from dataclasses import dataclass


@dataclass
class TenetBridge:
    def load(self, path: str) -> dict:
        return {"path": path}
