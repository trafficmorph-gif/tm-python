from enum import Enum

class MetricsExportConfigTemporality(str, Enum):
    CUMULATIVE = "CUMULATIVE"
    DELTA = "DELTA"

    def __str__(self) -> str:
        return str(self.value)
