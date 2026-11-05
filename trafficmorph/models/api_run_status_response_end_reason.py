from enum import Enum

class ApiRunStatusResponseEndReason(str, Enum):
    ABORTED = "ABORTED"
    COMPLETED = "COMPLETED"

    def __str__(self) -> str:
        return str(self.value)
