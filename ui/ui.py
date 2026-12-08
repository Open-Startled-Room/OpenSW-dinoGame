import pygame
from config import WIDTH, HEIGHT, BLACK


class UI:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 56)
        self.score_font = pygame.font.Font(None, 36)
        self.badge_font = pygame.font.Font(None, 28)
        self.info_font = pygame.font.Font(None, 32)

        self.score = 0.0
        self.high_score = 0
        self.record_to_beat = 0
        self.new_best_achieved = False
        self.new_best_timer = 0.0

    def update(self, dt):
        # 생존 시간에 비례해 초당 10점씩 증가
        self.score += 10 * dt
        current_int = int(self.score)

        # 기존 최고기록이 있는 상태에서 새로 돌파하는 순간 표시 활성화
        if (
            self.record_to_beat > 0
            and not self.new_best_achieved
            and current_int > self.record_to_beat
        ):
            self.new_best_achieved = True
            self.new_best_timer = 2.0

        if current_int > self.high_score:
            self.high_score = current_int

        if self.new_best_timer > 0.0:
            self.new_best_timer = max(0.0, self.new_best_timer - dt)

    def draw(self, screen, state):
        if state == "start":
            self._draw_center_text(
                screen,
                self.title_font,
                "DINO GAME",
                HEIGHT // 2 - 50,
            )
            if self.high_score > 0:
                self._draw_center_text(
                    screen,
                    self.score_font,
                    f"BEST {self.high_score}",
                    HEIGHT // 2 - 5,
                )
            self._draw_center_text(
                screen,
                self.info_font,
                "Press SPACE to Start",
                HEIGHT // 2 + 40,
            )

        elif state == "running":
            current_int = int(self.score)
            best_color = (200, 50, 50) if self.new_best_achieved else BLACK

            # 왼쪽 상단에 BEST와 현재 점수를 함께 배치
            best_surface = self.score_font.render(
                f"BEST {self.high_score}", True, best_color
            )
            best_rect = best_surface.get_rect(topleft=(20, 20))
            screen.blit(best_surface, best_rect)

            score_surface = self.score_font.render(
                f"{current_int}", True, BLACK
            )
            score_rect = score_surface.get_rect(topleft=(20, 52))
            screen.blit(score_surface, score_rect)

            # 돌파 직후 2초 동안만 점멸하며 표시한 뒤 사라짐
            show_badge = (
                self.new_best_achieved
                and self.new_best_timer > 0.0
                and int(self.new_best_timer * 8) % 2 == 0
            )
            if show_badge:
                badge_surface = self.badge_font.render(
                    "NEW BEST!", True, (200, 50, 50)
                )
                badge_rect = badge_surface.get_rect(
                    midleft=(score_rect.right + 14, score_rect.centery)
                )
                screen.blit(badge_surface, badge_rect)

        elif state == "game_over":
            best_label = (
                f"NEW BEST {self.high_score}"
                if self.new_best_achieved
                else f"BEST {self.high_score}"
            )
            self._draw_center_text(
                screen,
                self.title_font,
                "GAME OVER",
                HEIGHT // 2 - 75,
            )
            self._draw_center_text(
                screen,
                self.score_font,
                best_label,
                HEIGHT // 2 - 20,
            )
            self._draw_center_text(
                screen,
                self.score_font,
                f"Score: {int(self.score)}",
                HEIGHT // 2 + 15,
            )
            self._draw_center_text(
                screen,
                self.info_font,
                "Press SPACE to Restart",
                HEIGHT // 2 + 65,
            )

    def reset(self):
        self.record_to_beat = self.high_score
        self.score = 0.0
        self.new_best_achieved = False
        self.new_best_timer = 0.0

    def _draw_center_text(self, screen, font, text, y):
        surface = font.render(text, True, BLACK)
        rect = surface.get_rect(center=(WIDTH // 2, y))
        screen.blit(surface, rect)