from pydantic import BaseModel


class RequestData(BaseModel):
    data: str
