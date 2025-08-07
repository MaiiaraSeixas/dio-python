from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException, status
from pydantic import UUID4
from sqlalchemy.future import select

# Importamos os Schemas para validar a entrada e saída de dados
from workout_api.editoras.schemas import EditoraIn, EditoraOut
# Importamos o Modelo para interagir com o banco de dados
from workout_api.editoras.models import EditoraModel
# Importamos a dependência que nos dá acesso à sessão do banco de dados
from workout_api.contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post(
    '/', 
    summary='Criar uma nova Editora',
    status_code=status.HTTP_201_CREATED,
    response_model=EditoraOut,
)
async def post(
    db_session: DatabaseDependency, 
    editora_in: EditoraIn = Body(...)
) -> EditoraOut:
    editora_out = EditoraOut(id=uuid4(), **editora_in.model_dump())
    editora_model = EditoraModel(**editora_out.model_dump())
    
    db_session.add(editora_model)
    await db_session.commit()
    await db_session.refresh(editora_model)

    return editora_out
    
    
@router.get(
    '/', 
    summary='Consultar todas as Editoras',
    status_code=status.HTTP_200_OK,
    response_model=list[EditoraOut],
)
async def query(db_session: DatabaseDependency) -> list[EditoraOut]:
    editoras: list[EditoraOut] = (await db_session.execute(select(EditoraModel))).scalars().all()
    
    return editoras


@router.get(
    '/{id}', 
    summary='Consulta uma Editora pelo id',
    status_code=status.HTTP_200_OK,
    response_model=EditoraOut,
)
async def get(id: UUID4, db_session: DatabaseDependency) -> EditoraOut:
    editora: EditoraOut = (
        await db_session.execute(select(EditoraModel).filter_by(id=id))
    ).scalars().first()

    if not editora:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Editora não encontrada no id: {id}'
        )
    
    return editora