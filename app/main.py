# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from typing import List

from .schemas import Item, ItemCreate
from .repositories import ItemRepository, InMemoryItemRepository
from .services import ItemService

app = FastAPI()


# 依存性注入ポイント：ここをテストで差し替える
def get_repository() -> ItemRepository:
    # 実際はここでDBセッションを張ったりする
    return InMemoryItemRepository()


def get_item_service(repo: ItemRepository = Depends(get_repository)) -> ItemService:
    return ItemService(repo)


@app.get("/items", response_model=List[Item])
def list_items(service: ItemService = Depends(get_item_service)) -> List[Item]:
    return service.list_items()


@app.post("/items", response_model=Item)
def create_item(
    body: ItemCreate,
    service: ItemService = Depends(get_item_service),
) -> Item:
    try:
        return service.create_item(body)
    except ValueError as e:
        # ビジネス例外をHTTPにマッピング（Presenter的）
        raise HTTPException(status_code=400, detail=str(e))
