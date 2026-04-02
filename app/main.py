from fastapi import FastAPI
from .database import init_db
from contextlib import asynccontextmanager


# Initialize the database
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    lifespan=lifespan
)  # Criando objeto FastApi e passando a função de lifespan para gerenciar o cilo de vida da aplicação,
# garantindo que o banco de dados seja inicializado antes de processar as requisições.


# routes
from .routes import users

app.include_router(users.router)
