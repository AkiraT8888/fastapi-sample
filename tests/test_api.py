# tests/test_api.py
from fastapi.testclient import TestClient

from app.main import app, get_repository
from app.repositories import InMemoryItemRepository, ItemRepository


# テスト専用の“モックDB”
class TestInMemoryRepo(InMemoryItemRepository):
    __test__ = False
    pass

test_repo = TestInMemoryRepo()


def override_get_repository() -> ItemRepository:
     # 毎リクエスト同じインスタンスを返す
    return test_repo


# 依存性を差し替え（これがモックDB利用のキモ）
app.dependency_overrides[get_repository] = override_get_repository

client = TestClient(app)


def test_create_and_list_items():
    # 1件作成
    res = client.post("/items", json={"name": "Apple"})
    assert res.status_code == 200
    data = res.json()
    assert data["id"] == 1
    assert data["name"] == "Apple"

    # 2件目作成
    res = client.post("/items", json={"name": "Orange"})
    assert res.status_code == 200
    data2 = res.json()
    assert data2["id"] == 2
    assert data2["name"] == "Orange"

    # 一覧取得
    res = client.get("/items")
    assert res.status_code == 200
    items = res.json()
    assert len(items) == 2
    assert items[0]["name"] == "Apple"
    assert items[1]["name"] == "Orange"


def test_create_item_validation_error():
    # name 空で投げる → HTTP 400
    res = client.post("/items", json={"name": ""})
    assert res.status_code == 400
    body = res.json()
    assert "name must not be empty" in body["detail"]
