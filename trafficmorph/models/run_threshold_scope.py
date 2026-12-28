from enum import Enum

class RunThresholdScope(str, Enum):
    TEST = "test"

    def __str__(self) -> str:
        return str(self.value)
