import pygame

PLAYER_COLOR = (100, 180, 255)
BOT_COLOR = (255, 100, 100)
IT_OUTLINE_COLOR = (255, 220, 0)
RADIUS = 20
OUTLINE_WIDTH = 4


def draw_filled_circle(screen, x, y, color):
    pygame.draw.circle(screen, color, (int(x), int(y)), RADIUS)


def draw_outlined_circle(screen, x, y, color):
    pygame.draw.circle(screen, color, (int(x), int(y)), RADIUS)
    pygame.draw.circle(screen, IT_OUTLINE_COLOR, (int(x), int(y)), RADIUS, OUTLINE_WIDTH)
