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

    def jump(self):
        """지면에 있을 때만 점프 허용 (2단 점프 방지)"""
        if not self.is_jumping:
            self.is_jumping = True
            self.vel_y = float(JUMP_VELOCITY)

    def update(self, dt=1 / FPS):
        """매 프레임 중력 적용 및 지면 착지 판정 (dt: 초 단위 경과 시간)"""
        if self.is_jumping:
            self.vel_y += GRAVITY * dt
            self.bottom_y += self.vel_y * dt

            if self.bottom_y >= GROUND_Y:
                self.bottom_y = float(GROUND_Y)
                self.vel_y = 0.0
                self.is_jumping = False

            self.rect.bottom = round(self.bottom_y)

    def draw(self, screen):
        """화면에 캐릭터 그리기"""
        pygame.draw.rect(screen, BLACK, self.rect)


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Player Test - Step 2 (Jump & Gravity)")
    clock = pygame.time.Clock()

    player = Player()
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    player.jump()
                elif event.key == pygame.K_r:
                    player.reset()

        player.update(dt)

        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, GROUND_Y), (WIDTH, GROUND_Y), 2)
        player.draw(screen)
        pygame.display.flip()

    pygame.quit()