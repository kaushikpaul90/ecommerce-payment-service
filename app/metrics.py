from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "payment_requests_total",
    "Total payment requests"
)

REQUEST_LATENCY = Histogram(
    "payment_request_latency_seconds",
    "Payment latency"
)

ERROR_COUNT = Counter(
    "payment_errors_total",
    "Payment errors"
)
