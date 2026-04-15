"""Process model used by the scheduler scaffold."""

from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class Process:
    """Minimal process representation."""

    pid: int
    metadata: Dict[str, Any] = field(default_factory=dict)
