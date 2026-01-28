from app.schemas.manutencao import (
    ManutencaoBase,
    ManutencaoCreate,
    ManutencaoUpdate,
    Manutencao
)

from app.schemas.material import (
    MaterialBase,
    MaterialCreate,
    MaterialUpdate,
    Material,
    MaterialConsumo,
    MaterialManutencao
)

__all__ = [
    # Schemas de Manutenção
    "ManutencaoBase",
    "ManutencaoCreate",
    "ManutencaoUpdate",
    "Manutencao",

    # Schemas de Material
    "MaterialBase",
    "MaterialCreate",
    "MaterialUpdate",
    "Material",
    "MaterialConsumo",
    "MaterialManutencao"
]