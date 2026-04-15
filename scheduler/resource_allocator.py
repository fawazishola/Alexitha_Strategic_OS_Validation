"""Resource allocation logic."""

from dataclasses import dataclass
from typing import Iterable


@dataclass
class ResourceAllocator:
    """Placeholder allocator for CPU and memory resources."""

    def allocate(self, processes: Iterable[object]) -> dict:
        return {"allocated": len(list(processes))}
