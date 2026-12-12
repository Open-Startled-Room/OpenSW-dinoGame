import pygame
from player.player import Player
from obstacle.obstacle import ObstacleManager
from background.background import Background
from ui.ui import UI
from config import WIDTH, HEIGHT, FPS, GAME_SPEED

# Pygame 초기화
pygame.init()

# 게임 화면 생성
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Runner Game")
pygame.key.stop_text_input()

# 프레임 관리 객체 생성
clock = pygame.time.Clock()

# 캐릭터 생성
player = Player()

# 배경 생성
background = Background()

# 장애물 관리자 생성
obstacles = ObstacleManager()

# UI 생성
ui = UI()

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
                    player.jump()

                elif state == "game_over":
                    player.reset()
                    background.reset()
                    obstacles.reset()
                    ui.reset()
                    state = "running"
                    print("Game Restart!")

            elif event.key == pygame.K_ESCAPE:
                running = False

            # 임시 게임 오버 테스트
            # elif event.key == pygame.K_g:
            #     if state == "running":
            #         state = "game_over"
            #         print("Game Over!")

    # 게임 상태 갱신
    if state == "running":
        keys = pygame.key.get_pressed()
        player.duck(keys[pygame.K_DOWN])
        player.update(dt)
        background.update(dt, GAME_SPEED)
        obstacles.update(dt, GAME_SPEED)

        # 캐릭터와 장애물 충돌 판정
        player_hitbox = player.get_hitbox()
        if any(player_hitbox.colliderect(obs.rect) for obs in obstacles.obstacles):
            state = "game_over"
            print("Game Over!")

        if state == "running":
            ui.update(dt)

    # 화면 그리기
    background.draw(screen)
    obstacles.draw(screen)
    player.draw(screen)
    ui.draw(screen, state)

    # 화면 갱신
    pygame.display.flip()

# Pygame 종료
pygame.quit()