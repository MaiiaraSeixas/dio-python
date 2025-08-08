# Arquivo: store/schemas/product.py (CÓDIGO COMPLETO E CORRIGIDO)

# Importações necessárias para o funcionamento do código
from decimal import Decimal  # Tipo para representar números decimais com precisão
from typing import Annotated, Optional  # Para anotações de tipo e campos opcionais
from pydantic import BaseModel, Field, AfterValidator, UUID4, ConfigDict, model_validator  # Componentes do Pydantic para validação de dados
from datetime import datetime, UTC  # Para manipulação de datas/horas e fuso horário UTC
from bson import Decimal128  # Tipo específico do MongoDB para armazenar decimais com precisão

# Classe base que configura comportamentos comuns para todos os esquemas
class BaseSchemaMixin(BaseModel):
    # Configuração do Pydantic para permitir conversão automática de objetos para dicionários
    model_config = ConfigDict(from_attributes=True)

# Classe base para esquemas de saída (respostas da API)
class OutSchema(BaseModel):
    # Campo obrigatório: ID único do produto (UUID4)
    id: UUID4 = Field()
    # Campo obrigatório: Data de criação do registro
    created_at: datetime = Field()
    # Campo obrigatório: Data da última atualização do registro
    updated_at: datetime = Field()

    # Validador que é executado ANTES da validação padrão do Pydantic
    @model_validator(mode="before")
    def set_schema(cls, data):
        """
        Converte Decimal128 do MongoDB para Decimal nativo do Python.
        Isso é necessário porque o Pydantic não entende Decimal128 nativamente,
        mas entende o tipo Decimal do Python.
        """
        # Verifica se os dados são um dicionário (formato típico do MongoDB)
        if isinstance(data, dict):
            # Itera sobre todos os itens do dicionário
            for key, value in data.items():
                # Se o valor for do tipo Decimal128 (formato do MongoDB)
                if isinstance(value, Decimal128):
                    # Converte para string e depois para Decimal do Python
                    data[key] = Decimal(str(value))
        return data

# Classe base para dados de produtos (contém campos comuns)
class ProductBase(BaseSchemaMixin):
    # Campo obrigatório: Nome do produto (string)
    name: str = Field(..., description="Product name")
    # Campo obrigatório: Quantidade em estoque (inteiro)
    quantity: int = Field(..., description="Product quantity")
    # Campo obrigatório: Preço do produto (Decimal para precisão monetária)
    price: Decimal = Field(..., description="Product price")
    # Campo obrigatório: Status do produto (booleano: ativo/inativo)
    status: bool = Field(..., description="Product status")

# Esquema para dados de entrada (criação de produtos)
# Herda de ProductBase para obter todos os campos obrigatórios
# e de BaseSchemaMixin para configurações comuns
class ProductIn(ProductBase, BaseSchemaMixin):
    ...  # Passo vazio - herda todos os campos de ProductBase

# Esquema para dados de saída (resposta da API)
# Herda de ProductIn para manter os campos do produto
# e de OutSchema para adicionar campos de sistema (id, datas)
class ProductOut(ProductIn, OutSchema):
    ...  # Passo vazio - combina campos de ProductIn e OutSchema

# Função de validação para conversão de Decimal para Decimal128
def convert_decimal_128(v):
    """
    Converte um valor Decimal do Python para Decimal128 do MongoDB.
    Usado como validador para campos que precisam ser armazenados no MongoDB.
    """
    return Decimal128(str(v))

# Tipo anotado que aplica automaticamente a conversão Decimal -> Decimal128
# Útil para campos que serão persistidos no MongoDB
Decimal_ = Annotated[Decimal, AfterValidator(convert_decimal_128)]

# Esquema para atualização de produtos (todos os campos são opcionais)
class ProductUpdate(BaseSchemaMixin):
    # Campo opcional: Nova quantidade (se não informado, mantém atual)
    quantity: Optional[int] = Field(None, description="Product quantity")
    # Campo opcional: Novo preço (usa Decimal_ para conversão automática)
    price: Optional[Decimal_] = Field(None, description="Product price")
    # Campo opcional: Novo status (se não informado, mantém atual)
    status: Optional[bool] = Field(None, description="Product status")

# Esquema para resposta de atualização de produtos
# Herda de ProductOut para manter a estrutura completa do produto
class ProductUpdateOut(ProductOut):
    ...  # Passo vazio - reaproveita a estrutura de ProductOut