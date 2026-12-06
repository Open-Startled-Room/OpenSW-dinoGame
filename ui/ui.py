import pygame
from config import WIDTH, HEIGHT, WHITE, BLACK


class UI:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 56)
        self.score_font = pygame.font.Font(None, 36)
        self.info_font = pygame.font.Font(None, 32)
        self.score = 0.0

    def update(self, dt):
        # 생존 시간에 비례해 초당 10점씩 증가
        self.score += 10 * dt

    def draw(self, screen, state):
        if state == "start":
            self._draw_center_text(
                screen,
                self.title_font,
                "RUNNER GAME",
                HEIGHT // 2 - 40,
            )
            self._draw_center_text(
                screen,
                self.info_font,
                "Press SPACE to Start",
                HEIGHT // 2 + 20,
            )

        elif state == "running":
            score_text = f"Score: {int(self.score)}"
            surface = self.score_font.render(score_text, True, BLACK)
            rect = surface.get_rect(topright=(WIDTH - 20, 20))
            screen.blit(surface, rect)

        elif state == "game_over":
            self._draw_center_text(
                screen,
                self.title_font,
                "GAME OVER",
                HEIGHT // 2 - 55,
            )
            self._draw_center_text(
                screen,
                self.score_font,
                f"Final Score: {int(self.score)}",
                HEIGHT // 2,
            )
            self._draw_center_text(
                screen,
                self.info_font,
                "Press SPACE to Restart",
                HEIGHT // 2 + 45,
            )

    def reset(self):
        self.score = 0.0

    def _draw_center_text(self, screen, font, text, y):
        surface = font.render(text, True, BLACK)
        rect = surface.get_rect(center=(WIDTH // 2, y))
        screen.blit(surface, rect)