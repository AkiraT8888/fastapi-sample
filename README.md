# FastAPI Clean Architecture Sample

このリポジトリは、**FastAPI + Clean Architecture（UseCase / Repository / Schema 分離）**  
に基づいたシンプルな API デモプロジェクトです。

面接や技術アピールのために、以下を意識した構成になっています：

- UseCase 層（ビジネスロジック）
- Repository 層（抽象と実装）
- Schema（Pydantic）
- Presentation（FastAPI Controller）
- 依存性注入 (DI)
- モック DB を用いたテスト（Unit / Integration）

---

## 📁 プロジェクト構成

app/
├── main.py # Presentation（FastAPI Controller）
├── schemas.py # Pydantic Schemas (DTO)
├── repositories.py # Repository 抽象 + InMemory 実装
└── services.py # UseCase（ビジネスロジック）

tests/
├── test_service.py # Unit Test（UseCase 単体テスト）
└── test_api.py # Integration Test（API + DI + Mock DB）
