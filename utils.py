def extract_features(data: str):
    if data is None:
        data = ""
    return [
        len(data),
        sum(c.isdigit() for c in data),
        data.count(" "),
    ]
