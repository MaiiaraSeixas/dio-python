# Este arquivo define como "armazenar" uma editora.
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from workout_api.contrib.models import BaseModel
from workout_api.livros.models import LivroModel

class EditoraModel(BaseModel):
    __tablename__ = 'editoras'
    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    endereco: Mapped[str] = mapped_column(String(60), nullable=False)
    # Uma editora também pode ter vários livros!
    livros: Mapped[list['LivroModel']] = relationship(back_populates="editora")