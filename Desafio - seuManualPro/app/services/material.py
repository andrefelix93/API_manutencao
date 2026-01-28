from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.material import Material
from app.schemas.material import MaterialCreate, MaterialUpdate


class MaterialService:
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[Material]:
        return db.query(Material).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_id(db: Session, material_id: int) -> Optional[Material]:
        return db.query(Material).filter(Material.id == material_id).first()

    @staticmethod
    def create(db: Session, material: MaterialCreate) -> Material:
        db_material = Material(**material.model_dump())
        db.add(db_material)
        db.commit()
        db.refresh(db_material)
        return db_material

    @staticmethod
    def update(db: Session, material_id: int, material_update: MaterialUpdate) -> Optional[Material]:
        db_material = db.query(Material).filter(Material.id == material_id).first()
        if not db_material:
            return None

        update_data = material_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_material, field, value)

        db.commit()
        db.refresh(db_material)
        return db_material

    @staticmethod
    def delete(db: Session, material_id: int) -> bool:
        db_material = db.query(Material).filter(Material.id == material_id).first()
        if not db_material:
            return False

        db.delete(db_material)
        db.commit()
        return True