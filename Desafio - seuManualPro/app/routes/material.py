from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.core import get_db
from app.schemas.material import Material, MaterialCreate, MaterialUpdate
from app.services.material import MaterialService

router = APIRouter(prefix="/materiais", tags=["materiais"])


@router.get("/", response_model=List[Material])
def listar_materiais(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista todos os materiais cadastrados"""
    materiais = MaterialService.get_all(db, skip=skip, limit=limit)
    return materiais


@router.get("/{material_id}", response_model=Material)
def buscar_material(
    material_id: int,
    db: Session = Depends(get_db)
):
    """Busca um material pelo ID"""
    material = MaterialService.get_by_id(db, material_id)
    if not material:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material não encontrado"
        )
    return material


@router.post("/", response_model=Material, status_code=status.HTTP_201_CREATED)
def criar_material(
    material: MaterialCreate,
    db: Session = Depends(get_db)
):
    """Cria um novo material"""
    return MaterialService.create(db, material)


@router.put("/{material_id}", response_model=Material)
def atualizar_material(
    material_id: int,
    material_update: MaterialUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza um material existente"""
    material = MaterialService.update(db, material_id, material_update)
    if not material:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material não encontrado"
        )
    return material


@router.delete("/{material_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_material(
    material_id: int,
    db: Session = Depends(get_db)
):
    """Deleta um material"""
    success = MaterialService.delete(db, material_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material não encontrado"
        )
    return None