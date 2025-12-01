import re
from ml_model import ids_model
from database import store_log

SIGNATURES = [
    r"(union(.*?)select)",
    r"(drop(.*?)table)",
    r"(--|#|/\*)",
    r"((<script>)|(%3Cscript%3E))"
]


def signature_based_detection(payload: str) -> bool:
    if not payload:
        return False
    for pattern in SIGNATURES:
        if re.search(pattern, payload, re.IGNORECASE):
            return True
    return False


def anomaly_detection(values) -> bool:
    return ids_model.predict(values) == -1


def detect_attack(request_body, features):
    body_str = str(request_body)
    sig = signature_based_detection(body_str)
    anomaly = anomaly_detection(features)

    if sig or anomaly:
        store_log({
            "type": "intrusion",
            "signature_detected": sig,
            "anomaly_detected": anomaly,
            "request": body_str
        })
        return True

    return False
