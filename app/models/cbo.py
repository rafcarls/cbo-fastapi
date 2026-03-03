from pydantic import BaseModel, Field


class CBO(BaseModel):
    codigo: str = Field(example="010105")
    titulo: str = Field(example="Oficial general da aeronáutica")


class ErrorResponse(BaseModel):
    detail: str = Field(example="CBO não encontrado")