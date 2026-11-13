from enum import Enum

class HttpAuthRequestType(str, Enum):
    BASIC = "basic"
    DIGEST = "digest"

    def __str__(self) -> str:
        return str(self.value)
