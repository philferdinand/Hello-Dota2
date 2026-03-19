from fastapi import FastAPI
from app.routers import player

app = FastAPI()

app.include_router(player.router)

@app.get("/")
def root():
    return {"message": "Dota2 Stats API is running!"}