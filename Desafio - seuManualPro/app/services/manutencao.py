from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.manutencao import Manutencao
from app.models.material import Material
from app.models.manutencao_material import ManutencaoMaterial
from app.schemas.manutencao import ManutencaoCreate, ManutencaoUpdate
from app.schemas.material import MaterialConsumo


class ManutencaoService:
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[Manutencao]:
        return db.query(Manutencao).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_id(db: Session, manutencao_id: int) -> Optional[Manutencao]:
        return db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()

    @staticmethod
    def create(db: Session, manutencao: ManutencaoCreate) -> Manutencao:
        db_manutencao = Manutencao(**manutencao.model_dump())
        db.add(db_manutencao)
        db.commit()
        db.refresh(db_manutencao)
        return db_manutencao

    @staticmethod
    def update(db: Session, manutencao_id: int, manutencao_update: ManutencaoUpdate) -> Optional[Manutencao]:
        db_manutencao = db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()
        if not db_manutencao:
            return None

        update_data = manutencao_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_manutencao, field, value)

        db.commit()
        db.refresh(db_manutencao)
        return db_manutencao

    @staticmethod
    def delete(db: Session, manutencao_id: int) -> bool:
        db_manutencao = db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()
        if not db_manutencao:
            return False

        db.delete(db_manutencao)
        db.commit()
        return True

    @staticmethod
    def adicionar_material(db: Session, manutencao_id: int, material_consumo: MaterialConsumo) -> Optional[
        ManutencaoMaterial]:
        # Verificar se a manutenção existe
        manutencao = db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()
        if not manutencao:
            return None

        # Verificar se a manutenção está finalizada
        if manutencao.status.lower() in ["finalizada", "concluída", "fechada"]:
            raise ValueError("Não é possível adicionar materiais a uma manutenção finalizada")

        # Verificar se o material existe
        material = db.query(Material).filter(Material.id == material_consumo.material_id).first()
        if not material:
            return None

        # Verificar se já existe associação
        existing = db.query(ManutencaoMaterial).filter(
            ManutencaoMaterial.manutencao_id == manutencao_id,
            ManutencaoMaterial.material_id == material_consumo.material_id
        ).first()

        if existing:
            # Atualizar quantidade existente
            existing.quantidade += material_consumo.quantidade
        else:
            # Criar nova associação
            existing = ManutencaoMaterial(
                manutencao_id=manutencao_id,
                material_id=material_consumo.material_id,
                quantidade=material_consumo.quantidade
            )
            db.add(existing)

        db.commit()
        db.refresh(existing)
        return existing

    @staticmethod
    def remover_material(db: Session, manutencao_id: int, material_id: int) -> bool:
        # Verificar se a manutenção existe e não está finalizada
        manutencao = db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()
        if not manutencao:
            return False

        if manutencao.status.lower() in ["finalizada", "concluída", "fechada"]:
            raise ValueError("Não é possível remover materiais de uma manutenção finalizada")

        # Remover associação
        association = db.query(ManutencaoMaterial).filter(
            ManutencaoMaterial.manutencao_id == manutencao_id,
            ManutencaoMaterial.material_id == material_id
        ).first()

        if not association:
            return False

        db.delete(association)
        db.commit()
        return True

    @staticmethod
    def atualizar_quantidade_material(
            db: Session,
            manutencao_id: int,
            material_id: int,
            quantidade: float
    ) -> Optional[ManutencaoMaterial]:
        # Verificar se a manutenção existe e não está finalizada
        manutencao = db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()
        if not manutencao:
            return None

        if manutencao.status.lower() in ["finalizada", "concluída", "fechada"]:
            raise ValueError("Não é possível atualizar materiais de uma manutenção finalizada")

        # Buscar associação
        association = db.query(ManutencaoMaterial).filter(
            ManutencaoMaterial.manutencao_id == manutencao_id,
            ManutencaoMaterial.material_id == material_id
        ).first()

        if not association:
            return None

        association.quantidade = quantidade
        db.commit()
        db.refresh(association)
        return association