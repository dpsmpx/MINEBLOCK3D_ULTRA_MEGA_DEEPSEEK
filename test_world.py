# test_world.py
from world import World


def test_generate_flat_world():
    w = World(size=5)
    assert len(w.blocks) == 25
    assert w.get_block((0, 0, 0)) == 1
    assert w.get_block((4, 0, 4)) == 1
    assert w.get_block((5, 0, 5)) is None


def test_set_and_remove_block():
    w = World(size=5)
    assert w.set_block((2, 1, 2), 2) is True
    assert w.get_block((2, 1, 2)) == 2
    assert w.set_block((2, 1, 2), 3) is False  # уже занято
    assert w.remove_block((2, 1, 2)) is True
    assert w.get_block((2, 1, 2)) is None


def test_out_of_bounds():
    w = World(size=5)
    assert w.set_block((-1, 0, 0), 1) is False
    assert w.set_block((0, 0, 5), 1) is False


def test_unbreakable_block():
    w = World(size=5)
    # Искусственно добавляем неломаемый блок (в BLOCK_TYPES его нет → breakable=False по умолчанию)
    w.blocks[(0, 1, 0)] = 99
    assert w.remove_block((0, 1, 0)) is False
