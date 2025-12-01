import datetime

# Simple in-memory database (replace with MongoDB / SQL / Cloud DB in production)
LOGS = []


def store_log(entry: dict):
    entry["timestamp"] = str(datetime.datetime.utcnow())
    LOGS.append(entry)
    return True


def get_logs():
    return LOGS
