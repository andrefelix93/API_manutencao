from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database.core import Base


class ManutencaoMaterial(Base):
    __tablename__ = "manutencao_materiais"

    id = Column(Integer, primary_key=True, index=True)
    manutencao_id = Column(Integer, ForeignKey("manutencoes.id", ondelete="CASCADE"), nullable=False)
    material_id = Column(Integer, ForeignKey("materiais.id", ondelete="CASCADE"), nullable=False)
    quantidade = Column(Float, nullable=False, default=1.0)

    # Relações
    manutencao = relationship("Manutencao", back_populates="materiais_associados")
    material = relationship("Material", back_populates="manutencoes")