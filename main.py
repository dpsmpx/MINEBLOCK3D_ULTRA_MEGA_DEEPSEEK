# main.py
from ursina import *
from world import World, BLOCK_TYPES

app = Ursina()
window.title = "Minecraft Clone — MVP"
window.borderless = False
window.color = color.rgb(135, 206, 235)  # небо

world = World(size=20)

# Визуализация существующих блоков
block_entities = {}


def spawn_block_entity(pos, block_id):
    e = Entity(
        model="cube",
        position=pos,
        color=BLOCK_TYPES[block_id]["color"],
        collider="box",
    )
    block_entities[pos] = e
    return e


for pos, bid in world.blocks.items():
    spawn_block_entity(pos, bid)

# Игрок
player = FirstPersonController(
    position=(10, 2, 10),
    speed=8,
    jump_height=2,
    gravity=1,
)
player.cursor.visible = False

# Выбор блока
selected_block_id = 1
hud_text = Text(
    text=f"Блок: {BLOCK_TYPES[selected_block_id]['name']}",
    origin=(0, 0),
    y=-0.45,
    scale=1.5,
    background=True,
)


def update_hud():
    hud_text.text = f"Блок: {BLOCK_TYPES[selected_block_id]['name']} (1-4)"


def input(key):
    global selected_block_id
    if key in ("1", "2", "3", "4"):
        selected_block_id = int(key)
        update_hud()
    if key == "escape":
        application.quit()


def update():
    # ЛКМ — сломать блок
    if mouse.left:
        hit = mouse.hovered_entity
        if hit and hit.position in block_entities:
            pos = tuple(int(v) for v in hit.position)
            if world.remove_block(pos):
                destroy(block_entities.pop(pos))

    # ПКМ — поставить блок
    if mouse.right:
        hit = mouse.hovered_entity
        if hit and hit.position in block_entities:
            normal = mouse.normal
            target_pos = (
                int(hit.position[0] + normal[0]),
                int(hit.position[1] + normal[1]),
                int(hit.position[2] + normal[2]),
            )
            if world.set_block(target_pos, selected_block_id):
                spawn_block_entity(target_pos, selected_block_id)


update_hud()
app.run()
