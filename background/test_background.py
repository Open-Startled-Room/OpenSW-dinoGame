"""
test_background.py  —  background.py 단독 테스트

다른 팀원의 모듈 없이 배경/지면 스크롤만 확인하는 파일.
    Space : 일시정지 / 다시 움직이기
    R     : reset() 호출 (처음 화면으로 돌아가는지 확인)
    ESC   : 종료
"""

import sys
from pathlib import Path

import pygame

# config.py 는 상위 폴더(프로젝트 최상위)에 있으므로 import 검색 경로에 추가
sys.path.append(str(Path(__file__).resolve().parent.parent))

from config import WIDTH, HEIGHT, FPS, GAME_SPEED, GROUND_Y, PLAYER_X, PLAYER_WIDTH, PLAYER_HEIGHT
from background import Background

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("test_background")
clock = pygame.time.Clock()

background = Background()
moving = True
running = True

while running:
    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                moving = not moving
            elif event.key == pygame.K_r:
                background.reset()

    if moving:
        background.update(dt, GAME_SPEED)

    background.draw(screen)

    # 캐릭터 위치 참고용 임시 사각형 (실제 캐릭터는 팀원 2 담당)
    pygame.draw.rect(
        screen, (139, 112, 178),
        (PLAYER_X, GROUND_Y - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT),
    )

    pygame.display.flip()

pygame.quit()
