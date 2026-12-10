from pydantic import BaseModel

class ServerCreate(BaseModel):
    name: str
    host:str
    description: str | None = None


class ServerResponse(ServerCreate):
    id:int