from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime
from .material import MaterialManutencao


class ManutencaoBase(BaseModel):
    resumo: str
    descricao: Optional[str] = None
    status: Optional[str] = "aberta"


class ManutencaoCreate(ManutencaoBase):
    pass


class ManutencaoUpdate(BaseModel):
    resumo: Optional[str] = None
    descricao: Optional[str] = None
    status: Optional[str] = None


class Manutencao(ManutencaoBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None
    materiais: List[MaterialManutencao] = []
    custo_total_materiais: float = 0.0

    @classmethod
    def from_orm_with_materiais(cls, obj):
        # Converter para dicionário e adicionar materiais
        manutencao_dict = {
            "id": obj.id,
            "resumo": obj.resumo,
            "descricao": obj.descricao,
            "status": obj.status,
            "criado_em": obj.criado_em,
            "atualizado_em": obj.atualizado_em,
            "materiais": [
                MaterialManutencao.from_association(item)
                for item in obj.materiais_associados
            ],
            "custo_total_materiais": obj.custo_total_materiais
        }
        return cls(**manutencao_dict)