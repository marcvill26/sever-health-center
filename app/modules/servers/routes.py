from fastapi import APIRouter

from app.modules.servers.schemas import(
    ServerCreate,
    ServerResponse
)

from app.modules.servers.service import(
    create_server,
    get_servers
)

router = APIRouter(prefix="/servers", tags=["Servers"])

@router.get("/", response_model=list[ServerResponse])
def list_servers():
    return get_servers()

@router.post("/",response_model=ServerResponse)
def create(server: ServerCreate):
    return create_server(server)