import random
import pygame


class Obstacle:
    def __init__(self, x, y, width, height, speed, kind="cactus"):
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed
        self.kind = kind

    def update(self):
        self.rect.x -= self.speed

    def is_off_screen(self):
        return self.rect.right < 0

    def draw(self, screen):
        color = (200, 70, 70) if self.kind == "bird" else (50, 150, 50)
        pygame.draw.rect(screen, color, self.rect)


class ObstacleManager:
    def __init__(self, screen_width, ground_y):
        self.screen_width = screen_width
        self.ground_y = ground_y
        self.obstacles = []
        self.spawn_timer = 0
        self.spawn_interval = 90

    def reset(self):
        self.obstacles.clear()
        self.spawn_timer = 0

    def update(self, score=0):
        speed = min(15, 6 + score // 100)
        current_interval = max(45, self.spawn_interval - (score // 150) * 5)

        self.spawn_timer += 1
        if self.spawn_timer >= current_interval:
            self.spawn_timer = 0
            self._spawn_obstacle(speed, score)

        for obs in self.obstacles:
            obs.update()

        self.obstacles = [obs for obs in self.obstacles if not obs.is_off_screen()]

    def _spawn_obstacle(self, speed, score):
        kind = "cactus"
        height = random.choice([40, 55])
        width = random.choice([25, 35])
        y = self.ground_y - height

        if score >= 200 and random.random() < 0.3:
            kind = "bird"
            width, height = 40, 28
            y = self.ground_y - random.choice([45, 85])

        self.obstacles.append(
            Obstacle(self.screen_width + 10, y, width, height, speed, kind)
        )

    def draw(self, screen):
        for obs in self.obstacles:
            obs.draw(screen)

    def check_collision(self, player_rect):
        hit_player = player_rect.inflate(-8, -8)
        for obs in self.obstacles:
            if hit_player.colliderect(obs.rect.inflate(-6, -6)):
                return True
        return False


def main():
    pygame.init()
    width, height = 600, 220
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("ObstacleManager 시각 테스트")
    clock = pygame.time.Clock()

    ground_y = 175
    manager = ObstacleManager(screen_width=width, ground_y=ground_y)

    # 테스트용 임시 공룡(파란 사각형) 점프 상태 변수
    player_rect = pygame.Rect(70, ground_y - 44, 34, 44)
    vel_y = 0
    gravity = 0.8
    jump_power = -13

    score = 0
    hit_flash_timer = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player_rect.bottom >= ground_y:
                    vel_y = jump_power
                elif event.key == pygame.K_r:
                    manager.reset()
                    score = 0

        # 임시 플레이어 점프 물리
        vel_y += gravity
        player_rect.y += vel_y
        if player_rect.bottom >= ground_y:
            player_rect.bottom = ground_y
            vel_y = 0

        # 장애물 갱신 및 점수 증가
        manager.update(score=score)
        score += 1

        # 충돌 판정 확인
        if manager.check_collision(player_rect):
            hit_flash_timer = 15
        elif hit_flash_timer > 0:
            hit_flash_timer -= 1

        # 화면 그리기
        bg_color = (255, 225, 225) if hit_flash_timer > 0 else (245, 245, 245)
        screen.fill(bg_color)
        pygame.draw.line(screen, (60, 60, 60), (0, ground_y), (width, ground_y), 3)

        player_color = (220, 40, 40) if hit_flash_timer > 0 else (40, 100, 210)
        pygame.draw.rect(screen, player_color, player_rect)
        manager.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()