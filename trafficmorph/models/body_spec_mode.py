from enum import Enum

class BodySpecMode(str, Enum):
    FILE = "file"
    MULTIPART = "multipart"
    RAW = "raw"

    def __str__(self) -> str:
        return str(self.value)
