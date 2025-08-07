# Este arquivo define o "formulário" de uma editora.

from typing import Annotated
from pydantic import Field, UUID4
from workout_api.contrib.schemas import BaseSchema

class EditoraIn(BaseSchema):
    nome: Annotated[str, Field(description='Nome da editora', example='HarperCollins', max_length=50)]
    endereco: Annotated[str, Field(description='Endereço da editora', example='Rua X, Q02', max_length=60)]

class EditoraLivro(BaseSchema):
    nome: Annotated[str, Field(description='Nome da editora', example='HarperCollins', max_length=50)]

class EditoraOut(EditoraIn):
    id: Annotated[UUID4, Field(description='Identificador da editora')]