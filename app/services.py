# app/services.py
from typing import List
from .schemas import Item, ItemCreate
from .repositories import ItemRepository


class ItemService:
    """ユースケース（ビジネスロジック）"""

    def __init__(self, repo: ItemRepository) -> None:
        self.repo = repo

    def list_items(self) -> List[Item]:
        return self.repo.list_items()

    def create_item(self, data: ItemCreate) -> Item:
        # ここに本来はバリデーションやビジネスルールを書く
        if not data.name:
            raise ValueError("name must not be empty")
        return self.repo.create_item(data)
