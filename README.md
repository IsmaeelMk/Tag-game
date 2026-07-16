# Tag Game — Teaching Skeleton

A two-circle tag game built with Python and pygame. This repo is a **skeleton** — the game loop and drawing helpers are ready to run, but the core OOP logic is left for you to implement.

---

## Folder structure

```
tag_game/
├── main.py               # Game loop (working; entity logic left as TODOs)
├── entities/
│   ├── __init__.py       # Re-exports Entity, Player, Bot
│   ├── entity.py         # Abstract base class
│   ├── player.py         # Player subclass stub
│   └── bot.py            # Bot subclass stub
├── exceptions.py         # Custom exception stub
└── utils/
    ├── __init__.py
    └── drawing.py        # Circle drawing helpers (fully implemented)
```

---

## What is already implemented

| File | What's done |
|------|-------------|
| `main.py` | pygame init, window, game loop, event handling, delta-time clock, render flush |
| `utils/drawing.py` | `draw_filled_circle` and `draw_outlined_circle` — ready to use |
| `entity.py` | `__init__` constructor, `total_entities_spawned` class attribute, `is_it` read-only property |
| `exceptions.py` | `InvalidTagError` class definition |

---

## What you need to build

Work through the files in roughly this order:

1. **`entity.py` — `distance_to(self, other)`**
   Compute straight-line distance between two entities. Used for collision detection and chase/flee direction.

2. **`entity.py` — `is_valid_spawn_position(x, y)`** *(static method)*
   Return `True` if the position is inside the screen bounds.

3. **`entity.py` — `tag(self)`**
   Flip `__is_it`. Raise `InvalidTagError` when the call would be invalid.

4. **`player.py` — `update(self, dt)` and `draw(self, screen)`**
   Arrow-key movement; draw as a filled or outlined circle depending on `self.is_it`.

5. **`bot.py` — `update(self, dt)` and `draw(self, screen)`**
   Chase the player when IT, flee when not. Use `distance_to` for direction. Draw with the same IT indicator.

6. **`main.py` — wire it all together**
   Spawn entities, call `update` and `draw` each frame, detect tag collisions, handle `InvalidTagError`.

---

## OOP concepts covered

| Concept | Where |
|---------|-------|
| Abstract base class (`ABC`, `@abstractmethod`) | `Entity` |
| Inheritance | `Player(Entity)`, `Bot(Entity)` |
| Polymorphism | calling `entity.update()` / `entity.draw()` on a mixed list |
| Encapsulation (`@property`, name mangling) | `Entity.__is_it` / `Entity.is_it` |
| Class attributes | `Entity.total_entities_spawned` |
| Static methods | `Entity.is_valid_spawn_position` |
| Custom exceptions | `InvalidTagError`, raised in `tag()` |
| Composition | `main.py` holds and coordinates multiple entity objects |

---

## Running the skeleton

```bash
pip install pygame
python main.py
```

The window will open and close cleanly. Nothing will appear until you implement the entity classes and uncomment the imports in `main.py`.
