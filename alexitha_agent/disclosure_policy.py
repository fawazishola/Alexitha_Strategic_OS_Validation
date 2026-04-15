"""Disclosure policy logic for Alexitha."""

from dataclasses import dataclass


@dataclass
class DisclosurePolicy:
    """Placeholder disclosure policy."""

    def should_disclose(self, context: dict) -> bool:
        return False
