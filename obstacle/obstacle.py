"""
obstacle.py  —  장애물 생성 및 이동 담당 (feature/obstacle)

화면 오른쪽에서 왼쪽으로 이동하는 장애물을 생성하고 갱신하는 모듈.
점수나 충돌 판정은 다른 모듈/main.py 에서 처리한다.

main.py 에서의 사용법
    obstacles = ObstacleManager()
    obstacles.update(dt, speed)   # state == "running" 일 때만 호출
    obstacles.draw(screen)        # 배경 다음, 캐릭터와 함께 그리기
    obstacles.reset()             # 재시작할 때
"""

import random

import pygame

from config import WIDTH, GROUND_Y

# ---------------------------------------------------------------
# 색상 (장애물 파일 안에서만 쓰는 값이라 config.py 를 건드리지 않음)
# ---------------------------------------------------------------
CACTUS_COLOR = (50, 150, 50)
BIRD_COLOR = (200, 70, 70)

# ---------------------------------------------------------------
# 세부 설정
# ---------------------------------------------------------------
SPAWN_INTERVAL = 1.5             # 장애물 생성 간격(초)
DEFAULT_OBSTACLE_SPEED = 360.0   # 기본 이동 속도(픽셀/초)
SPAWN_MARGIN_X = 10              # 화면 오른쪽 밖 생성 여유 거리(픽셀)
BIRD_SPAWN_CHANCE = 0.25         # 새 장애물 등장 확률


class Obstacle:
    def __init__(self, x, y, width, height, speed, kind="cactus"):
        self.rect = pygame.Rect(int(x), int(y), int(width), int(height))
        self.pos_x = float(x)
        self.speed = max(0.0, float(speed))
        self.kind = kind

    def update(self, dt):
        if dt <= 0:
            return
        self.pos_x -= self.speed * dt
        self.rect.x = int(self.pos_x)

    def is_off_screen(self):
        return self.rect.right < 0

    def draw(self, screen):
        color = BIRD_COLOR if self.kind == "bird" else CACTUS_COLOR
        pygame.draw.rect(screen, color, self.rect)


class ObstacleManager:
    def __init__(self, screen_width=WIDTH, ground_y=GROUND_Y):
        self.screen_width = screen_width
        self.ground_y = ground_y
        self.obstacles = []
        self.spawn_timer = 0.0
        self.spawn_interval = SPAWN_INTERVAL

    # -----------------------------------------------------------
    # 필수 규격 1: update(dt, speed=None)
    # -----------------------------------------------------------
    def update(self, dt, speed=None):
        if dt <= 0 or self.screen_width <= 0:
            return

        effective_speed = (
            DEFAULT_OBSTACLE_SPEED if speed is None else max(0.0, float(speed))
        )

        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0.0
            self._spawn_obstacle(effective_speed)

        for obs in self.obstacles:
            obs.update(dt)

        self.obstacles = [obs for obs in self.obstacles if not obs.is_off_screen()]

    def _spawn_obstacle(self, speed):
        kind = "cactus"
        height = random.choice([40, 55])
        width = random.choice([25, 35])
        y = self.ground_y - height

        if random.random() < BIRD_SPAWN_CHANCE:
            kind = "bird"
            width, height = 40, 28
            y = self.ground_y - random.choice([45, 85])

        spawn_x = self.screen_width + SPAWN_MARGIN_X
        self.obstacles.append(
            Obstacle(spawn_x, y, width, height, speed, kind)
        )

    # -----------------------------------------------------------
    # 필수 규격 2: draw(screen)
    # -----------------------------------------------------------
    def draw(self, screen):
        for obs in self.obstacles:
            obs.draw(screen)

    # -----------------------------------------------------------
    # 필수 규격 3: reset()
    # -----------------------------------------------------------
    def reset(self):
        self.obstacles.clear()
        self.spawn_timer = 0.0