from enum import Enum

class MetricsExportConfigRequestTemporality(str, Enum):
    CUMULATIVE = "CUMULATIVE"
    DELTA = "DELTA"

    def __str__(self) -> str:
        return str(self.value)
