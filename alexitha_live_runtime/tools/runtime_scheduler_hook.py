"""Hook for scheduler integration in live runtime."""

from dataclasses import dataclass


@dataclass
class RuntimeSchedulerHook:
    def install(self) -> bool:
        return True
