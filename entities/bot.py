import math
from utils.drawing import draw_filled_circle, draw_outlined_circle
from .entity import Entity

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
COLOR = (255, 100, 100)


class Bot(Entity):

    def __init__(self, x, y, speed, player):
        super().__init__(x, y, speed)
        self.player = player  # reference to the Player instance

    def update(self, dt):

        dist = self.distance_to(self.player)

        dx = (self.player.x - self.x) /dist
        dy = (self.player.y - self.y)/dist


        if self.is_it == False:
            self.x -= dx * self.speed * dt
            self.y -= dy * self.speed * dt
        
        else:
            self.x += dx * self.speed * dt
            self.y += dy * self.speed * dt

        self.x = max(0, min(self.x, SCREEN_WIDTH))
        self.y = max(0, min(self.y, SCREEN_HEIGHT))

        """
        TODO: Move the bot toward or away from the player.

        Steps:
          1. Get the distance to the player:
                dist = self.distance_to(self.player)
             If dist is 0, return early (nothing to do).

          2. Compute the direction vector from self to player:
                dx = (self.player.x - self.x) / dist
                dy = (self.player.y - self.y) / dist

          3. If self.is_it is True  → chase: move TOWARD the player.
                self.x += dx * self.speed * dt
                self.y += dy * self.speed * dt

             If self.is_it is False → flee: move AWAY from the player.
                self.x -= dx * self.speed * dt
                self.y -= dy * self.speed * dt

          4. Clamp to screen bounds (same as Player.update).
        """
        pass

    def draw(self, screen):
        if self.is_it == True:
            draw_outlined_circle(screen,self.x,self.y,COLOR)
        else:
            draw_filled_circle(screen,self.x,self.y,COLOR)

        """
        TODO: Draw the bot on screen.

        - If self.is_it is True  → call draw_outlined_circle(screen, self.x, self.y, COLOR)
        - If self.is_it is False → call draw_filled_circle(screen, self.x, self.y, COLOR)
        """
        
