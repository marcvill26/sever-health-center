from fastapi import FastAPI
from app.modules.servers.routes import router as servers_router


app = FastAPI(
    title ="server Health Center",
    version="1.0.0"
)

app.include_router(servers_router)

@app.get("/")
def root():
    return{
        "message":"Server Health Center API"
    }