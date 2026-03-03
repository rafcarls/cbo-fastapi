import json
from functools import lru_cache

from app.core.config import CBO_PATH
from app.utils.text import normalize


@lru_cache
def load_data() -> tuple[list[dict], dict[str, dict]]:
    with open(CBO_PATH, encoding="utf-8") as f:
        data = json.load(f)

    indexed = {item["codigo"]: item for item in data}

    for item in data:
        item["_search"] = normalize(item["titulo"])

    return data, indexed


def get_all(titulo: str | None = None) -> list[dict]:
    data, _ = load_data()

    if titulo is None:
        return [
            {"codigo": item["codigo"], "titulo": item["titulo"]}
            for item in data
        ]

    q_norm = normalize(titulo)

    return [
        {"codigo": item["codigo"], "titulo": item["titulo"]}
        for item in data
        if q_norm in item["_search"]
    ]


def get_by_codigo(codigo: str) -> dict | None:
    _, indexed = load_data()
    return indexed.get(codigo)