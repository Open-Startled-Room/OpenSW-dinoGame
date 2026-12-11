import os
import sys
import pygame

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from config import (
    BLACK,
    FPS,
    GRAVITY,
    GROUND_Y,
    HEIGHT,
    JUMP_VELOCITY,
    PLAYER_HEIGHT,
    PLAYER_WIDTH,
    PLAYER_X,
    WHITE,
    WIDTH,
)


class Player:
    def __init__(self):
        self.stand_size = (PLAYER_WIDTH, PLAYER_HEIGHT)
        self.rect = pygame.Rect(0, 0, *self.stand_size)
        self.reset()

    def reset(self):
        """게임 시작 및 재시작 시 캐릭터 위치와 상태 초기화"""
        self.rect.size = self.stand_size
        self.rect.x = PLAYER_X
        self.rect.bottom = GROUND_Y

        self.bottom_y = float(GROUND_Y)
        self.vel_y = 0.0
        self.is_jumping = False

    def draw(self, screen):
        """화면에 캐릭터 그리기"""
        pygame.draw.rect(screen, BLACK, self.rect)


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Player Test - Step 1")
    clock = pygame.time.Clock()

    player = Player()
    running = True

    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, GROUND_Y), (WIDTH, GROUND_Y), 2)
        player.draw(screen)
        pygame.display.flip()

    pygame.quit()