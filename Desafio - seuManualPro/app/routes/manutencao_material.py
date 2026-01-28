from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database.core import get_db
from app.schemas.manutencao import (
    ManutencaoCreate,
    ManutencaoUpdate,
    ManutencaoMaterialCreate
)
from app.services.manutencao_service import ManutencaoService

router = APIRouter()


@router.get("/manutencoes", response_model=List[ManutencaoList])
def listar_manutencoes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista todas as manutenções com custo total."""
    manutencoes = ManutencaoService.get_manutencoes(db, skip=skip, limit=limit)
    resultado = []
    for manutencao in manutencoes:
        custo_total = ManutencaoService.calcular_custo_total_materiais(manutencao)
        resultado.append(ManutencaoList(
            id=manutencao.id,
            resumo=manutencao.resumo,
            status=manutencao.status,
            custo_total_materiais=custo_total
        ))
    return resultado


@router.get("/manutencoes/{manutencao_id}", response_model=Manutencao)
def obter_manutencao(
    manutencao_id: int,
    db: Session = Depends(get_db)
):
    """Obtém uma manutenção específica com todos os materiais e custos."""
    manutencao = ManutencaoService.get_manutencao(db, manutencao_id)
    return ManutencaoService.formatar_resposta_manutencao(manutencao)


@router.post("/manutencoes", response_model=Manutencao, status_code=status.HTTP_201_CREATED)
def criar_manutencao(
    manutencao: ManutencaoCreate,
    db: Session = Depends(get_db)
):
    """Cria uma nova manutenção."""
    return ManutencaoService.create_manutencao(db, manutencao)


@router.put("/manutencoes/{manutencao_id}", response_model=Manutencao)
def atualizar_manutencao(
    manutencao_id: int,
    manutencao_update: ManutencaoUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza uma manutenção existente."""
    return ManutencaoService.update_manutencao(db, manutencao_id, manutencao_update)


@router.delete("/manutencoes/{manutencao_id}", status_code=status.HTTP_200_OK)
def excluir_manutencao(
    manutencao_id: int,
    db: Session = Depends(get_db)
):
    """Exclui uma manutenção."""
    return ManutencaoService.delete_manutencao(db, manutencao_id)


@router.post("/manutencoes/{manutencao_id}/materiais", response_model=Manutencao)
def adicionar_material_manutencao(
    manutencao_id: int,
    material_data: ManutencaoMaterialCreate,
    db: Session = Depends(get_db)
):
    """
    Adiciona um material a uma manutenção.
    Não permitido se a manutenção estiver finalizada ou cancelada.
    """
    return ManutencaoService.adicionar_material(db, manutencao_id, material_data)


@router.delete("/manutencoes/{manutencao_id}/materiais/{material_id}", status_code=status.HTTP_200_OK)
def remover_material_manutencao(
    manutencao_id: int,
    material_id: int,
    db: Session = Depends(get_db)
):
    """
    Remove um material de uma manutenção.
    Não permitido se a manutenção estiver finalizada ou cancelada.
    """
    return ManutencaoService.remover_material(db, manutencao_id, material_id)