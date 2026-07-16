import pygame
from utils.drawing import draw_filled_circle, draw_outlined_circle
from .entity import Entity

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
COLOR = (100, 180, 255)


class Player(Entity):

    def update(self, dt):
        """
        Move the player based on arrow-key input each frame.

        Steps:
          1. Read the current keyboard state with pygame.key.get_pressed().
          2. For each arrow key that is held down, shift self.x or self.y by
             self.speed * dt  (distance = speed × time).
          3. Clamp self.x and self.y to keep the player inside the screen:
                self.x = max(0, min(self.x, SCREEN_WIDTH))
                self.y = max(0, min(self.y, SCREEN_HEIGHT))
        """
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.x -= self.speed * dt

        if keys[pygame.K_RIGHT]:
            self.x += self.speed * dt
        
        if keys[pygame.K_UP]:
            self.y -= self.speed * dt

        if keys[pygame.K_DOWN]:
            self.y += self.speed *dt


        # TODO: handle K_RIGHT, K_UP, and K_DOWN following the same pattern as K_LEFT above.
        # For each direction, decide which axis (x or y) changes and whether to add or subtract.


        self.x = max(0, min(self.x, SCREEN_WIDTH))
        self.y = max(0, min(self.y, SCREEN_HEIGHT))

    def draw(self, screen):

        if self.is_it == True:
            draw_outlined_circle(screen,self.x,self.y,COLOR)

        else:
            draw_filled_circle(screen,self.x,self.y,COLOR)
        """
        TODO: Draw the player on screen.

        - If self.is_it is True  → call draw_outlined_circle(screen, self.x, self.y, COLOR)
        - If self.is_it is False → call draw_filled_circle(screen, self.x, self.y, COLOR)
        """
        pass
