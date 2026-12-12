import pygame
# from player import Player
# from obstacle import ObstacleManager
# from background import Background
# from ui import UI
from config import WIDTH, HEIGHT, FPS, WHITE

# Pygame 초기화
pygame.init()

# 게임 화면 생성
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Runner Game")
pygame.key.stop_text_input()

# 프레임 관리 객체 생성
clock = pygame.time.Clock()

# 게임 실행 여부
running = True

# 게임 상태
state = "start"

# 게임 루프
while running:
    dt = clock.tick(FPS) / 1000

    # 이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 키보드 입력 처리
    if event.type == pygame.KEYDOWN:
        print(event.key, pygame.key.name(event.key), flush=True)

        if event.key == pygame.K_SPACE:
            if state == "start":
                state = "running"
                print("Game Start!")
                
            elif state == "running":
                print("Jump!")

            elif state == "game_over":
                state = "running"
                print("Game Restart!")

        elif event.key == pygame.K_ESCAPE:
            running = False

        # 임시 게임 오버 테스트
        elif event.key == pygame.K_g:
            if state == "running":
                state = "game_over"
                print("Game Over!")

    # 게임 상태 갱신
    if state == "running":
        pass

    # 화면 그리기
    screen.fill(WHITE)

    # 화면 갱신
    pygame.display.flip()

# Pygame 종료
pygame.quit()