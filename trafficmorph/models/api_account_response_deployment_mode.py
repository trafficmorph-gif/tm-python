from enum import Enum

class ApiAccountResponseDeploymentMode(str, Enum):
    CLOUD = "CLOUD"
    SELF_HOSTED = "SELF_HOSTED"

    def __str__(self) -> str:
        return str(self.value)
