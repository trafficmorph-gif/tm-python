from enum import Enum

class RunScenarioResultThresholdStatus(str, Enum):
    FAIL = "FAIL"
    PASS = "PASS"

    def __str__(self) -> str:
        return str(self.value)
