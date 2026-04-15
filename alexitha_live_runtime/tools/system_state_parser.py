"""System state parsing utilities."""

from dataclasses import dataclass


@dataclass
class SystemStateParser:
    def parse(self, raw_state: str) -> dict:
        return {"raw_state": raw_state}
