from enum import Enum

class RunThresholdMetric(str, Enum):
    AVGRPS = "avgRps"
    BLOCKED = "blocked"
    BYTESRECEIVED = "bytesReceived"
    BYTESSENT = "bytesSent"
    CHECKS = "checks"
    CONNECTING = "connecting"
    CUSTOM = "custom"
    DNS = "dns"
    ERRORRATE = "errorRate"
    P50 = "p50"
    P75 = "p75"
    P95 = "p95"
    P99 = "p99"
    PEAKRPS = "peakRps"
    RECEIVING = "receiving"
    REQUESTS = "requests"
    SENDING = "sending"
    TLS = "tls"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
