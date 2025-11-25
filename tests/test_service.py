# tests/test_service.py
from typing import List
from unittest.mock import Mock

from app.schemas import Item, ItemCreate
from app.services import ItemService
from app.repositories import ItemRepository


class FakeRepo(ItemRepository):
    """最低限の実装だけ持つテスト用 Repo"""

    def __init__(self) -> None:
        self.created: List[ItemCreate] = []
        self.items: List[Item] = []

    def list_items(self) -> List[Item]:
        return self.items

    def create_item(self, data: ItemCreate) -> Item:
        self.created.append(data)
        item = Item(id=len(self.created), name=data.name)
        self.items.append(item)
        return item


def test_create_item_success():
    repo = FakeRepo()
    service = ItemService(repo)

    item = service.create_item(ItemCreate(name="Book"))

    assert item.id == 1
    assert item.name == "Book"
    assert len(repo.items) == 1
    assert repo.items[0].name == "Book"


def test_create_item_empty_name_raises():
    repo = FakeRepo()
    service = ItemService(repo)

    # name が空の場合は ValueError
    try:
        service.create_item(ItemCreate(name=""))
        assert False, "ValueError expected"
    except ValueError as e:
        assert "name must not be empty" in str(e)
