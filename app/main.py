from fastapi import FastAPI

from . import store
from .models import Fitness

# build variant 5
app = FastAPI(title="Fitness service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/fitnesss")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/fitnesss")
def create(item: Fitness):
    store.add(item.name)
    return item
