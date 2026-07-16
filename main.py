import pygame
import sys
from entities import Player, Bot
import math

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (30, 30, 30)
COLLISION_RADIUS = 40  # tag triggers when the two circles overlap


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Tag Game")
    clock = pygame.time.Clock()

    # Entities are already spawned for you — no changes needed here.
    player = Player(x=400, y=300, speed=200)
    bot = Bot(x=100, y=100, speed=150, player=player)


    # The bot starts as IT.
    bot.tag()

    entities = [player, bot,]

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        # Update — calls the update() method you implement in each class.
        for entity in entities:
            entity.update(dt)


        # Tag collision — swap IT status when the player and bot touch.
        if player.distance_to(bot) < COLLISION_RADIUS :
                if bot.is_it:
                    bot.tag()
                    player.tag()

                elif player.is_it:
                    player.tag()
                    bot.tag()

        # Draw
        screen.fill(BACKGROUND_COLOR)
        for entity in entities:
            entity.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
