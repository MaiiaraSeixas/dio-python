# Este arquivo define como "armazenar" um gênero.
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from workout_api.contrib.models import BaseModel
from workout_api.livros.models import LivroModel

class GeneroModel(BaseModel):
    __tablename__ = 'generos'
    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    # Um gênero pode ter vários livros!
    livros: Mapped[list['LivroModel']] = relationship(back_populates="genero")