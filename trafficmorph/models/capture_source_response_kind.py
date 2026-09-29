from enum import Enum

class CaptureSourceResponseKind(str, Enum):
    S3 = "S3"
    SFTP = "SFTP"

    def __str__(self) -> str:
        return str(self.value)
