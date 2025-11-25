# app/repositories.py
from abc import ABC, abstractmethod
from typing import List
from .schemas import Item, ItemCreate


class ItemRepository(ABC):
    """DBアクセスの抽象インターフェース"""

    @abstractmethod
    def list_items(self) -> List[Item]:
        ...

    @abstractmethod
    def create_item(self, data: ItemCreate) -> Item:
        ...


class InMemoryItemRepository(ItemRepository):
    """本番用を想定した簡易メモリDB（今回はこれを“DB”とみなす）"""

    def __init__(self) -> None:
        self._items: List[Item] = []
        self._next_id = 1

    def list_items(self) -> List[Item]:
        return list(self._items)

    def create_item(self, data: ItemCreate) -> Item:
        item = Item(id=self._next_id, name=data.name)
        self._next_id += 1
        self._items.append(item)
        return item
