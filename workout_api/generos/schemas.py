# Este arquivo define o "formulário" de um gênero.

from typing import Annotated
from pydantic import UUID4, Field
from workout_api.contrib.schemas import BaseSchema

class GeneroIn(BaseSchema):
    nome: Annotated[str, Field(description='Nome do gênero', example='Fantasia', max_length=50)]

class GeneroOut(GeneroIn):
    id: Annotated[UUID4, Field(description='Identificador do gênero')]