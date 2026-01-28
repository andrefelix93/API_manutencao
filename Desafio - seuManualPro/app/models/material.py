from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from app.database.core import Base


class Material(Base):
    __tablename__ = "materiais"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False, index=True)
    descricao = Column(String, nullable=True)
    preco_unitario = Column(Float, nullable=False)
    unidade_medida = Column(String, default="unidade")

    # Relação com manutenções
    manutencoes = relationship("ManutencaoMaterial", back_populates="material", cascade="all, delete-orphan")