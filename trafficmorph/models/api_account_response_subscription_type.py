from enum import Enum

class ApiAccountResponseSubscriptionType(str, Enum):
    BUSINESS = "BUSINESS"
    SOLO = "SOLO"
    TEAM = "TEAM"

    def __str__(self) -> str:
        return str(self.value)
