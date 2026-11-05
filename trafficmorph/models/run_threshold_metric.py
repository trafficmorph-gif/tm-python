from enum import Enum

class RunThresholdMetric(str, Enum):
    AVGRPS = "avgRps"
    CHECKS = "checks"
    ERRORRATE = "errorRate"
    P50 = "p50"
    P75 = "p75"
    P95 = "p95"
    P99 = "p99"
    PEAKRPS = "peakRps"

    def __str__(self) -> str:
        return str(self.value)
