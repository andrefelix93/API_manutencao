from sqlalchemy import Column, Integer, String, DateTime, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database.core import Base


class Manutencao(Base):
    __tablename__ = "manutencoes"

    id = Column(Integer, primary_key=True, index=True)
    resumo = Column(String, nullable=False)
    descricao = Column(String, nullable=True)
    status = Column(String, default="aberta", nullable=False)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
    atualizado_em = Column(DateTime(timezone=True), onupdate=func.now())

    # Adicionar relação com materiais
    materiais_associados = relationship("ManutencaoMaterial", back_populates="manutencao", cascade="all, delete-orphan")

    # Propriedade para cálculo do custo total
    @property
    def custo_total_materiais(self):
        total = 0.0
        for item in self.materiais_associados:
            if item.material and item.material.preco_unitario:
                total += item.quantidade * item.material.preco_unitario
        return total