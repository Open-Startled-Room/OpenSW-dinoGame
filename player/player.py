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
        self.duck_size = (PLAYER_WIDTH + 14, int(PLAYER_HEIGHT * 0.6))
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
        self.is_ducking = False
        self.is_fast_falling = False

    def _apply_size(self, new_size):
        """서기/숙이기 전환 시 x좌표와 발바닥(bottom) 위치 유지"""
        self.rect.size = new_size
        self.rect.x = PLAYER_X
        self.rect.bottom = round(self.bottom_y)

    def jump(self):
        """지면에 있을 때만 점프 허용 (2단 점프 방지)"""
        if not self.is_jumping:
            self.is_jumping = True
            self.is_ducking = False
            self.is_fast_falling = False
            self._apply_size(self.stand_size)
            self.vel_y = float(JUMP_VELOCITY)

    def duck(self, active):
        """숙이기 제어 (공중에서 누르면 빠르게 하강)"""
        if active:
            if self.is_jumping:
                self.is_fast_falling = True
            else:
                self.is_fast_falling = False
                if not self.is_ducking:
                    self.is_ducking = True
                    self._apply_size(self.duck_size)
        else:
            self.is_fast_falling = False
            if self.is_ducking:
                self.is_ducking = False
                self._apply_size(self.stand_size)

    def update(self, dt=1 / FPS):
        """매 프레임 중력 적용 및 지면 착지 판정 (dt: 초 단위 경과 시간)"""
        if self.is_jumping:
            gravity = GRAVITY * 2.5 if self.is_fast_falling else GRAVITY
            self.vel_y += gravity * dt
            self.bottom_y += self.vel_y * dt

            if self.bottom_y >= GROUND_Y:
                self.bottom_y = float(GROUND_Y)
                self.vel_y = 0.0
                self.is_jumping = False
                self.is_fast_falling = False

            self.rect.bottom = round(self.bottom_y)

    def get_hitbox(self):
        """장애물 충돌 판정용 히트박스 반환"""
        return self.rect.inflate(-6, -4)

    def draw(self, screen):
        """화면에 캐릭터 그리기"""
        color = (80, 80, 80) if self.is_ducking else BLACK
        pygame.draw.rect(screen, color, self.rect)


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Player Test - Step 3 (Full Physics)")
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

        keys = pygame.key.get_pressed()
        player.duck(keys[pygame.K_DOWN])

        player.update(dt)

        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, GROUND_Y), (WIDTH, GROUND_Y), 2)
        player.draw(screen)
        pygame.display.flip()

    pygame.quit()