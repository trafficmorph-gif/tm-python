from enum import Enum

class RunScenarioResultStatus(str, Enum):
    COMPLETED = "COMPLETED"
    PAUSED = "PAUSED"
    RUNNING = "RUNNING"
    WAITING = "WAITING"

    def __str__(self) -> str:
        return str(self.value)
