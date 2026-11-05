from enum import Enum

class CheckRuleType(str, Enum):
    BODYCONTAINS = "bodyContains"
    BODYNOTCONTAINS = "bodyNotContains"
    HEADER = "header"
    JSON = "json"
    LATENCY = "latency"
    STATUS = "status"

    def __str__(self) -> str:
        return str(self.value)
