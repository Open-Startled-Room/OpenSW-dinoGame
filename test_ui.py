import pygame
from config import WIDTH, HEIGHT, FPS, WHITE
from ui.ui import UI  # ui 폴더 안의 ui.py에서 불러오기

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("UI Module Test")
clock = pygame.time.Clock()

ui = UI()
state = "start"
running = True

while running:
    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state == "start":
                state = "running"
            elif state == "running":
                state = "game_over"
            elif state == "game_over":
                ui.reset()
                state = "running"

    if state == "running":
        ui.update(dt)

    screen.fill(WHITE)
    ui.draw(screen, state)
    pygame.display.flip()

pygame.quit()