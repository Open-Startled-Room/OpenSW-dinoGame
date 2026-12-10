"""
background.py  —  배경 및 지면 담당 (feature/background)

캐릭터는 화면의 고정된 x좌표에 서 있고, 지면이 왼쪽으로 흘러가서
'달리고 있는 것처럼' 보이게 만드는 모듈.

main.py 에서의 사용법
    background = Background()
    background.update(dt, GAME_SPEED)   # state == "running" 일 때만 호출
    background.draw(screen)             # 반드시 캐릭터/장애물보다 먼저 그리기
    background.reset()                  # 재시작할 때
"""

import random

import pygame

from config import WIDTH, HEIGHT, GROUND_Y

# ---------------------------------------------------------------
# 색상 (배경 담당 파일 안에서만 쓰는 값이라 config.py 를 건드리지 않음)
# ---------------------------------------------------------------
SKY_COLOR = (247, 247, 247)        # 하늘 (거의 흰색)
GROUND_COLOR = (235, 235, 235)     # 지면 아래쪽 채우기
GROUND_LINE_COLOR = (83, 83, 83)   # 지면 경계선
PEBBLE_COLOR = (120, 120, 120)     # 지면 무늬 (작은 돌/선)

# ---------------------------------------------------------------
# 세부 설정
# ---------------------------------------------------------------
PEBBLE_COUNT = 40          # 지면 무늬 개수 (화면 한 폭 기준)
RANDOM_SEED = 42           # 매번 같은 무늬가 나오도록 고정 (reset 후에도 동일)


class Background:
    def __init__(self):
        # 배경 및 지면 무늬 데이터 초기화
        self.ground_offset = 0.0
        self.pebbles = self._create_pebbles()

    def _create_pebbles(self):
        # 지면 경계선 아래쪽에 짧은 선(돌멩이)들을 시드 기준으로 한 번 생성
        rng = random.Random(RANDOM_SEED)

        min_y = GROUND_Y + 6
        max_y = min(HEIGHT - 6, GROUND_Y + 40)
        # config.py의 GROUND_Y가 화면 하단과 너무 가깝거나 잘못된 경우에도 안전하게 처리
        if max_y < min_y:
            min_y = max(0, min(GROUND_Y + 2, HEIGHT - 2))
            max_y = max(min_y, HEIGHT - 2)

        pebbles = []
        for _ in range(PEBBLE_COUNT):
            pebbles.append({
                "x": rng.uniform(0, WIDTH),
                "y": rng.randint(min_y, max_y),
                "w": rng.randint(2, 10),
            })
        return pebbles

    # -----------------------------------------------------------
    # 필수 규격 1: update(dt, speed)
    # -----------------------------------------------------------
    def update(self, dt, speed):
        # 배경 및 지면 이동
        # dt    : 이전 프레임 이후 흐른 시간(초)
        # speed : 게임 속도(픽셀/초). 장애물과 같은 값을 받아야 지면과 장애물이 같이 움직임
        if dt <= 0 or WIDTH <= 0:
            return

        effective_speed = max(0.0, float(speed))
        self.ground_offset = (self.ground_offset + effective_speed * dt) % WIDTH

    # -----------------------------------------------------------
    # 필수 규격 2: draw(screen)
    # -----------------------------------------------------------
    def draw(self, screen):
        # 배경 및 지면 그리기 (그리는 순서: 하늘 → 지면)

        # 1) 하늘 (화면 전체를 칠해서 이전 프레임을 지우는 역할도 함)
        screen.fill(SKY_COLOR)

        # 2) 지면 아래쪽 영역
        ground_height = max(0, HEIGHT - GROUND_Y)
        if ground_height > 0:
            pygame.draw.rect(screen, GROUND_COLOR, (0, GROUND_Y, WIDTH, ground_height))

        # 3) 지면 경계선 (캐릭터 발이 닿는 선)
        pygame.draw.line(screen, GROUND_LINE_COLOR, (0, GROUND_Y), (WIDTH, GROUND_Y), 2)

        # 4) 지면 무늬 — 끊김 없는 반복
        #    0 ~ WIDTH 구간에 생성한 무늬를 오프셋만큼 왼쪽으로 옮겨 그리고,
        #    화면 폭(0 ~ WIDTH) 안에 걸치는 조각만 그려 불필요한 연산을 줄임.
        for p in self.pebbles:
            sx = (p["x"] - self.ground_offset) % WIDTH
            w = p["w"]
            y = p["y"]
            for draw_x in (sx, sx - WIDTH):
                if draw_x + w >= 0 and draw_x <= WIDTH:
                    x1 = int(draw_x)
                    x2 = int(draw_x + w)
                    pygame.draw.line(screen, PEBBLE_COLOR, (x1, y), (x2, y), 2)

    # -----------------------------------------------------------
    # 필수 규격 3: reset()
    # -----------------------------------------------------------
    def reset(self):
        # 스크롤 위치만 초기화 (무늬 배치는 시드 기준으로 동일 유지)
        self.ground_offset = 0.0