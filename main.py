from fastapi import FastAPI
from app.routers import user, ticket
from fastapi.staticfiles import StaticFiles

app = FastAPI(title = "HelpDesk API", description = "Sistema de Gestão de Chamados Técnicos", version = "1.0.0")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(user.router)
app.include_router(ticket.router)

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à HelpDesk API! O sistema está online."}