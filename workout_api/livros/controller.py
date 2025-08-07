from datetime import datetime
from uuid import uuid4
from typing import Optional
from fastapi import APIRouter, Body, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from pydantic import UUID4
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload # <-- IMPORTAÇÃO CORRIGIDA
from sqlalchemy.exc import IntegrityError

# Importamos os Schemas para validar a entrada e saída de dados
from workout_api.livros.schemas import LivroIn, LivroOut, LivroGet, LivroUpdate
# Importamos os Modelos para interagir com o banco de dados
from workout_api.livros.models import LivroModel
from workout_api.generos.models import GeneroModel
from workout_api.editoras.models import EditoraModel
# Importamos a dependência que nos dá acesso à sessão do banco de dados
from workout_api.contrib.dependencies import DatabaseDependency

router = APIRouter()

@router.post(
    '/', 
    summary='Criar um novo livro',
    status_code=status.HTTP_201_CREATED,
    response_model=LivroOut
)
async def post(
    db_session: DatabaseDependency, 
    livro_in: LivroIn = Body(...)
):
    genero_nome = livro_in.genero.nome
    editora_nome = livro_in.editora.nome

    # 1. Procuramos se o gênero informado existe. Se não, retornamos um erro 400.
    genero = (await db_session.execute(
        select(GeneroModel).filter_by(nome=genero_nome))
    ).scalars().first()
    if not genero:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f'O gênero {genero_nome} não foi encontrado.'
        )
    
    # 2. Procuramos se a editora informada existe. Se não, retornamos um erro 400.
    editora = (await db_session.execute(
        select(EditoraModel).filter_by(nome=editora_nome))
    ).scalars().first()
    if not editora:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f'A editora {editora_nome} não foi encontrada.'
        )
    
    try:
        # 3. Criamos o objeto LivroOut com os dados de entrada
        livro_out = LivroOut(id=uuid4(), created_at=datetime.utcnow(), **livro_in.model_dump())
        # 4. Convertemos o objeto para o formato do banco de dados (LivroModel)
        livro_model = LivroModel(**livro_out.model_dump(exclude={'genero', 'editora'}))
        
        # 5. Adicionamos as conexões com as tabelas de gênero e editora
        livro_model.genero_id = genero.pk_id
        livro_model.editora_id = editora.pk_id
        
        # 6. Salvamos no banco de dados
        db_session.add(livro_model)
        await db_session.commit()
    except IntegrityError:
        # 7. Tratamos o erro de integridade do ISBN duplicado, retornando um erro 303.
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER, 
            detail=f'Já existe um livro cadastrado com o ISBN: {livro_in.isbn}'
        )
    except Exception:
        # 8. Tratamos qualquer outro erro genérico
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail='Ocorreu um erro ao inserir os dados no banco'
        )

    return livro_out


@router.get(
    '/{id}', 
    summary='Consulta um Livro pelo id',
    status_code=status.HTTP_200_OK,
    response_model=LivroOut,
)
async def get(id: UUID4, db_session: DatabaseDependency) -> LivroOut:
    livro = (
        await db_session.execute(
            select(LivroModel)
            .options(
                selectinload(LivroModel.genero),
                selectinload(LivroModel.editora)
            )
            .filter_by(id=id)
        )
    ).scalars().first()

    if not livro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Livro não encontrado no id: {id}'
        )
    
    return livro

@router.get(
    '/', 
    summary='Consultar todos os Livros',
    status_code=status.HTTP_200_OK,
    response_model=Page[LivroOut],
)
async def query(
    db_session: DatabaseDependency, 
    titulo: Optional[str] = None, 
    isbn: Optional[str] = None
):
    query_statement = select(LivroModel).options(
        selectinload(LivroModel.genero),
        selectinload(LivroModel.editora)
    )
    
    if titulo:
        query_statement = query_statement.where(LivroModel.titulo.ilike(f'%{titulo}%'))
    if isbn:
        query_statement = query_statement.where(LivroModel.isbn == isbn)
    
    return await paginate(db_session, query_statement)


@router.patch(
    '/{id}', 
    summary='Atualizar um Livro pelo id',
    status_code=status.HTTP_200_OK,
    response_model=LivroOut,
)
async def patch(id: UUID4, db_session: DatabaseDependency, livro_up: LivroUpdate = Body(...)) -> LivroOut:
    livro: LivroOut = (
        await db_session.execute(select(LivroModel).filter_by(id=id))
    ).scalars().first()

    if not livro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Livro não encontrado no id: {id}'
        )
    
    livro_update = livro_up.model_dump(exclude_unset=True)
    for key, value in livro_update.items():
        setattr(livro, key, value)

    await db_session.commit()
    await db_session.refresh(livro)

    return livro


@router.delete(
    '/{id}', 
    summary='Deletar um Livro pelo id',
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete(id: UUID4, db_session: DatabaseDependency) -> None:
    livro: LivroOut = (
        await db_session.execute(select(LivroModel).filter_by(id=id))
    ).scalars().first()

    if not livro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Livro não encontrado no id: {id}'
        )
    
    await db_session.delete(livro)
    await db_session.commit()
