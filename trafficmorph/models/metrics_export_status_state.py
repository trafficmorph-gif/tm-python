from enum import Enum

class MetricsExportStatusState(str, Enum):
    FAILING = "FAILING"
    OK = "OK"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
