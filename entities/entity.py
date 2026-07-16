import math
from abc import ABC, abstractmethod


class Entity(ABC):
    # Shared across all instances — increments each time a new Entity is created.
    total_entities_spawned = 0

    def __init__(self, x, y, speed):
        self.x = x
        self.y = y
        self.speed = speed
        self.__is_it = False
        Entity.total_entities_spawned += 1

    # -------------------------------------------------------------------------
    # Encapsulation: __is_it is private; read it through this property.
    # You cannot write to it directly from outside the class.
    # -------------------------------------------------------------------------

    @property
    def is_it(self):
        """Return whether this entity is currently IT."""
        return self.__is_it

    def tag(self):
        """Flip this entity's IT status."""
        self._Entity__is_it = not self.__is_it

    def distance_to(self, other):
        """Return the straight-line distance between this entity and another."""
        return math.hypot(other.x - self.x, other.y - self.y)

    # -------------------------------------------------------------------------
    # Abstract methods — every subclass MUST implement these two.
    # -------------------------------------------------------------------------

    @abstractmethod
    def update(self, dt):
        """
        Advance this entity's state by one frame.

        dt  — seconds since the last frame. Multiply speed by dt so movement
              is the same regardless of frame rate: distance = speed * dt.
        """
        pass

    @abstractmethod
    def draw(self, screen):
        """
        Render this entity onto the pygame Surface.

        Use the helpers imported from utils.drawing:
          draw_filled_circle(screen, self.x, self.y, COLOR)   — when not IT
          draw_outlined_circle(screen, self.x, self.y, COLOR) — when IT
        """
        pass
