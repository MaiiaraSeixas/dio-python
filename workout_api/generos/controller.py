from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException, status
from pydantic import UUID4
from sqlalchemy.future import select
from sqlalchemy.exc import IntegrityError

# Importamos os Schemas para validar a entrada e saída de dados
from workout_api.generos.schemas import GeneroIn, GeneroOut
# Importamos o Modelo para interagir com o banco de dados
from workout_api.generos.models import GeneroModel
# Importamos a dependência que nos dá acesso à sessão do banco de dados
from workout_api.contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post(
    '/', 
    summary='Criar um novo Gênero',
    status_code=status.HTTP_201_CREATED,
    response_model=GeneroOut,
)
async def post(
    db_session: DatabaseDependency, 
    genero_in: GeneroIn = Body(...)
) -> GeneroOut:
    # Passo 1: Verifica se já existe um gênero com o mesmo nome
    genero_existente = (await db_session.execute(
        select(GeneroModel).filter_by(nome=genero_in.nome))
    ).scalars().first()

    if genero_existente:
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe um gênero cadastrado com o nome: {genero_in.nome}"
        )
    
    # Passo 2: Se o gênero não existe, tenta criar
    try:
        genero_out = GeneroOut(id=uuid4(), **genero_in.model_dump())
        genero_model = GeneroModel(**genero_out.model_dump())
        
        db_session.add(genero_model)
        await db_session.commit()
        await db_session.refresh(genero_model)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail='Ocorreu um erro ao inserir os dados no banco'
        )

    return genero_out
    
    
@router.get(
    '/', 
    summary='Consultar todos os Gêneros',
    status_code=status.HTTP_200_OK,
    response_model=list[GeneroOut],
)
async def query(db_session: DatabaseDependency) -> list[GeneroOut]:
    generos: list[GeneroOut] = (await db_session.execute(select(GeneroModel))).scalars().all()
    
    return generos


@router.get(
    '/{id}', 
    summary='Consulta um Gênero pelo id',
    status_code=status.HTTP_200_OK,
    response_model=GeneroOut,
)
async def get(id: UUID4, db_session: DatabaseDependency) -> GeneroOut:
    genero: GeneroOut = (
        await db_session.execute(select(GeneroModel).filter_by(id=id))
    ).scalars().first()

    if not genero:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Gênero não encontrado no id: {id}'
        )
    
    return genero
