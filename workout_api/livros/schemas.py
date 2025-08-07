# Este arquivo define o "formulário" de um livro e como ele deve ser exibido.
from typing import Annotated, Optional
from pydantic import Field, PositiveInt
from workout_api.generos.schemas import GeneroIn
from workout_api.editoras.schemas import EditoraLivro
from workout_api.contrib.schemas import BaseSchema, OutMixin


class Livro(BaseSchema):
    # Define os campos obrigatórios de um livro
    titulo: Annotated[str, Field(description='Título do livro', example='O Senhor dos Anéis', max_length=100)]
    isbn: Annotated[str, Field(description='ISBN do livro', example='9788533302273', max_length=13)]
    autor: Annotated[str, Field(description='Autor do livro', example='J.R.R. Tolkien', max_length=100)]
    ano_publicacao: Annotated[PositiveInt, Field(description='Ano de publicação do livro', example=1954)]
    genero: Annotated[GeneroIn, Field(description='Gênero do livro')]
    editora: Annotated[EditoraLivro, Field(description='Editora do livro')]


class LivroIn(Livro):
    # Schema para criação de novo livro (POST)
    pass


class LivroUpdate(BaseSchema):
    # Schema para atualização parcial de um livro (PATCH)
    titulo: Annotated[Optional[str], Field(description='Título do livro', example='O Senhor dos Anéis', max_length=100)] = None
    isbn: Annotated[Optional[str], Field(description='ISBN do livro', example='9788533302273', max_length=13)] = None
    autor: Annotated[Optional[str], Field(description='Autor do livro', example='J.R.R. Tolkien', max_length=100)] = None
    ano_publicacao: Annotated[Optional[PositiveInt], Field(description='Ano de publicação do livro', example=1954)] = None
    # Você pode adicionar `genero` e `editora` aqui também se quiser permitir atualizações desses campos


class LivroOut(Livro, OutMixin):
    # Schema de resposta detalhada com id e timestamps automáticos
    class Config:
        orm_mode = True  # Permite usar .from_orm() com objetos do banco


class LivroNomeIsbn(BaseSchema):
    # Schema simplificado para mostrar apenas nome e ISBN
    titulo: Annotated[str, Field(description='Título do livro', example='O Senhor dos Anéis', max_length=100)]
    isbn: Annotated[str, Field(description='ISBN do livro', example='9788533302273', max_length=13)]


class LivroGet(BaseSchema):
    # Schema resumido usado para listagens (GET /livros)
    titulo: Annotated[str, Field(description='Título do livro', example='O Senhor dos Anéis', max_length=100)]
    genero: Annotated[str, Field(description='Nome do gênero', example='Fantasia', max_length=50)]
    editora: Annotated[str, Field(description='Nome da editora', example='HarperCollins', max_length=50)]
