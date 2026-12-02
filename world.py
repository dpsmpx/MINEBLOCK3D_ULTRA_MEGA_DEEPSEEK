# world.py
from typing import Dict, Tuple, Optional

BlockPos = Tuple[int, int, int]

# Типы блоков: id -> цвет (для Ursina) и «твёрдость» (можно ли ломать)
BLOCK_TYPES = {
    1: {"name": "Трава", "color": (0.2, 0.7, 0.2), "breakable": True},
    2: {"name": "Земля", "color": (0.5, 0.3, 0.1), "breakable": True},
    3: {"name": "Камень", "color": (0.5, 0.5, 0.5), "breakable": True},
    4: {"name": "Кирпич", "color": (0.7, 0.2, 0.2), "breakable": True},
}


class World:
    """Логика воксельного мира. Не зависит от графического движка."""

    def __init__(self, size: int = 20):
        self.size = size
        self.blocks: Dict[BlockPos, int] = {}
        self._generate()

    def _generate(self) -> None:
        """Плоский мир: слой травы на y=0."""
        for x in range(self.size):
            for z in range(self.size):
                self.blocks[(x, 0, z)] = 1  # трава

    def get_block(self, pos: BlockPos) -> Optional[int]:
        return self.blocks.get(pos)

    def set_block(self, pos: BlockPos, block_id: int) -> bool:
        """Поставить блок. Нельзя ставить внутрь существующего или за пределы."""
        if pos in self.blocks:
            return False
        if not (0 <= pos[0] < self.size and 0 <= pos[2] < self.size):
            return False
        self.blocks[pos] = block_id
        return True

    def remove_block(self, pos: BlockPos) -> bool:
        """Удалить блок, если он есть и ломаемый."""
        block_id = self.blocks.get(pos)
        if block_id is None:
            return False
        if not BLOCK_TYPES.get(block_id, {}).get("breakable", False):
            return False
        del self.blocks[pos]
        return True
