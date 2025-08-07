# Este arquivo diz ao banco de dados como "armazenar" um livro.

from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from workout_api.contrib.models import BaseModel


class LivroModel(BaseModel):
    # Damos um nome para a "prateleira" onde os livros vão ficar.
    __tablename__ = 'livros'

    # Aqui definimos as "colunas" da nossa ficha de catalogação:
    # - pk_id: um número único para cada livro
    # - titulo: o nome do livro
    # - isbn: um código único que identifica o livro no mundo todo (importante!)
    # - autor: o nome do autor
    # - ano_publicacao: o ano em que foi publicado
    # - genero_id: um código que liga este livro a um Gênero
    # - editora_id: um código que liga este livro a uma Editora
    
    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100), nullable=False)
    isbn: Mapped[str] = mapped_column(String(13), unique=True, nullable=False)
    autor: Mapped[str] = mapped_column(String(100), nullable=False)
    ano_publicacao: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    genero_id: Mapped[int] = mapped_column(ForeignKey("generos.pk_id"))
    editora_id: Mapped[int] = mapped_column(ForeignKey("editoras.pk_id"))

    # Essas linhas ajudam o FastAPI a entender as conexões entre os modelos
    # Exemplo: um livro "pertence" a um gênero e a uma editora.
    genero: Mapped['GeneroModel'] = relationship(back_populates="livros")
    editora: Mapped['EditoraModel'] = relationship(back_populates="livros")