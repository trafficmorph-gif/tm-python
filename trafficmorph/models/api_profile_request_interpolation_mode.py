from enum import Enum

class ApiProfileRequestInterpolationMode(str, Enum):
    LINEAR = "LINEAR"
    SPLINE = "SPLINE"

    def __str__(self) -> str:
        return str(self.value)
