from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Pantry Pal")


class Item(BaseModel):
    name: str
    quantity: int = 1


ITEMS: list[Item] = []


@app.get("/items")
def list_items() -> list[Item]:
    return ITEMS


@app.post("/items")
def add_item(item: Item) -> Item:
    ITEMS.append(item)
    return item
