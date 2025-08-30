from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import engine
from app.models import SQLModel
from app.routers import ingredients, recipes
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    # ✅ Called once on startup
    SQLModel.metadata.create_all(engine)
    yield
   
app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # or ["http://localhost:8080"] for your specific frontend port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Include routers
app.include_router(ingredients.router)
app.include_router(recipes.router)












