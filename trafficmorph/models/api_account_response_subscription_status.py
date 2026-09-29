from enum import Enum

class ApiAccountResponseSubscriptionStatus(str, Enum):
    ACTIVE = "ACTIVE"
    CANCELED = "CANCELED"
    NONE = "NONE"
    PAST_DUE = "PAST_DUE"

    def __str__(self) -> str:
        return str(self.value)
