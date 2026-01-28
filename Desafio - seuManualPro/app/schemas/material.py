from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime


class MaterialBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco_unitario: float
    unidade_medida: Optional[str] = "unidade"


class MaterialCreate(MaterialBase):
    pass


class MaterialUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco_unitario: Optional[float] = None
    unidade_medida: Optional[str] = None


class Material(MaterialBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None


class MaterialConsumo(BaseModel):
    material_id: int
    quantidade: float


class MaterialManutencao(Material):
    quantidade: float
    custo: float

    @classmethod
    def from_association(cls, association):
        material = association.material
        custo = association.quantidade * material.preco_unitario if material and material.preco_unitario else 0.0

        return cls(
            id=material.id,
            nome=material.nome,
            descricao=material.descricao,
            preco_unitario=material.preco_unitario,
            unidade_medida=material.unidade_medida,
            quantidade=association.quantidade,
            custo=custo,
            criado_em=material.criado_em,
            atualizado_em=material.atualizado_em
        )