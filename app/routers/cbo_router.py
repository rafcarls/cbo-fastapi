from fastapi import APIRouter, HTTPException, Query, Path

from app.models.cbo import CBO, ErrorResponse
from app.services.cbo_service import get_all, get_by_codigo

router = APIRouter(prefix="/cbo", tags=["CBO"])


@router.get(
    "",
    response_model=list[CBO],
    summary="Lista ou busca CBOs",
    description="""
Retorna todos os CBOs ou permite busca por título.

### Exemplos:

- `/cbo` → retorna todos
- `/cbo?q=militar` → busca por título
""",
)
def list_cbo(
    titulo: str | None = Query(default=None, min_length=3),
):
    return get_all(titulo)


@router.get(
    "/{codigo}",
    response_model=CBO,
    responses={404: {"model": ErrorResponse}},
    summary="Busca CBO por código",
    description="Retorna um CBO específico com base no código informado.",
)
def get_cbo(
    codigo: str = Path(...),
):
    cbo = get_by_codigo(codigo)

    if not cbo:
        raise HTTPException(status_code=404, detail="CBO não encontrado")

    return cbo