from enum import Enum

class RunScenarioResultLoadModel(str, Enum):
    RPS = "RPS"
    USERS = "USERS"

    def __str__(self) -> str:
        return str(self.value)
