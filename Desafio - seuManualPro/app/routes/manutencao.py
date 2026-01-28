from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.core import get_db
from app.schemas.manutencao import Manutencao, ManutencaoCreate, ManutencaoUpdate
from app.schemas.material import MaterialConsumo, MaterialManutencao
from app.services.manutencao import ManutencaoService

router = APIRouter(prefix="/manutencoes", tags=["manutencoes"])


@router.get("/", response_model=List[Manutencao])
def listar_manutencoes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista todas as manutenções"""
    manutencoes = ManutencaoService.get_all(db, skip=skip, limit=limit)
    # Converter cada manutenção para incluir materiais
    return [Manutencao.from_orm_with_materiais(m) for m in manutencoes]


@router.get("/{manutencao_id}", response_model=Manutencao)
def buscar_manutencao(
    manutencao_id: int,
    db: Session = Depends(get_db)
):
    """Busca uma manutenção pelo ID com seus materiais"""
    manutencao = ManutencaoService.get_by_id(db, manutencao_id)
    if not manutencao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Manutenção não encontrada"
        )
    return Manutencao.from_orm_with_materiais(manutencao)


@router.post("/", response_model=Manutencao, status_code=status.HTTP_201_CREATED)
def criar_manutencao(
    manutencao: ManutencaoCreate,
    db: Session = Depends(get_db)
):
    """Cria uma nova manutenção"""
    return ManutencaoService.create(db, manutencao)


@router.put("/{manutencao_id}", response_model=Manutencao)
def atualizar_manutencao(
    manutencao_id: int,
    manutencao_update: ManutencaoUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza uma manutenção existente"""
    manutencao = ManutencaoService.update(db, manutencao_id, manutencao_update)
    if not manutencao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Manutenção não encontrada"
        )
    return Manutencao.from_orm_with_materiais(manutencao)


@router.delete("/{manutencao_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_manutencao(
    manutencao_id: int,
    db: Session = Depends(get_db)
):
    """Deleta uma manutenção"""
    success = ManutencaoService.delete(db, manutencao_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Manutenção não encontrada"
        )
    return None


@router.post("/{manutencao_id}/materiais", status_code=status.HTTP_201_CREATED)
def adicionar_material_manutencao(
    manutencao_id: int,
    material_consumo: MaterialConsumo,
    db: Session = Depends(get_db)
):
    """Adiciona um material a uma manutenção"""
    try:
        association = ManutencaoService.adicionar_material(db, manutencao_id, material_consumo)
        if not association:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Manutenção ou material não encontrado"
            )
        return {"message": "Material adicionado com sucesso", "id": association.id}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete("/{manutencao_id}/materiais/{material_id}", status_code=status.HTTP_204_NO_CONTENT)
def remover_material_manutencao(
    manutencao_id: int,
    material_id: int,
    db: Session = Depends(get_db)
):
    """Remove um material de uma manutenção"""
    try:
        success = ManutencaoService.remover_material(db, manutencao_id, material_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Associação não encontrada"
            )
        return None
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.put("/{manutencao_id}/materiais/{material_id}")
def atualizar_quantidade_material(
    manutencao_id: int,
    material_id: int,
    quantidade: float,
    db: Session = Depends(get_db)
):
    """Atualiza a quantidade de um material em uma manutenção"""
    try:
        association = ManutencaoService.atualizar_quantidade_material(
            db, manutencao_id, material_id, quantidade
        )
        if not association:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Associação não encontrada"
            )
        return {"message": "Quantidade atualizada com sucesso", "id": association.id}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )