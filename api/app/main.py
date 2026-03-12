from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Hydro Risk API")

app.include_router(router)