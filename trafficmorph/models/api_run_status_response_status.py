from enum import Enum

class ApiRunStatusResponseStatus(str, Enum):
    COMPLETED = "COMPLETED"
    IDLE = "IDLE"
    PAUSED = "PAUSED"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
