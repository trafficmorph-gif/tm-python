from enum import Enum

class HttpOptionsCookies(str, Enum):
    ITERATION = "iteration"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
