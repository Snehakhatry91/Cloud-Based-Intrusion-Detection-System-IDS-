from fastapi import Request
from fastapi.responses import JSONResponse
from detection import detect_attack


async def intrusion_middleware(request: Request, call_next):
    body = {}
    try:
        body = await request.json()
    except Exception:
        body = {}

    try:
        content_length = int(request.headers.get("content-length", 0))
    except ValueError:
        content_length = 0

    client_host = request.client.host if request.client else "unknown"

    features = [
        len(str(body)),
        content_length,
        len(client_host)
    ]

    if detect_attack(body, features):
        return JSONResponse(
            {"message": "Intrusion detected! Request blocked."},
            status_code=403,
        )

    response = await call_next(request)
    return response
