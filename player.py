import pygame
import config

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = 32
        self.height = 32
        self.vel_y = 0
        self.vel_x = 0
        self.facing_right = True
        self.on_ground = False
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self._draw_bunny()

    def _draw_bunny(self):
        self.image.fill((0, 0, 0, 0))
        surf = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        pygame.draw.ellipse(surf, config.WHITE, (8, 14, 16, 16))
        
        pygame.draw.circle(surf, config.PINK, (6, 8), 4)
        pygame.draw.circle(surf, config.PINK, (26, 8), 4)
        pygame.draw.circle(surf, config.LIGHT_BLUE, (5, 5), 2)
        pygame.draw.circle(surf, config.LIGHT_BLUE, (27, 5), 2)
        
        pygame.draw.ellipse(surf, config.WHITE, (11, 11, 10, 10))
        
        pygame.draw.circle(surf, (30, 30, 30), (14, 15), 2)
        pygame.draw.circle(surf, (30, 30, 30), (18, 15), 2)
        pygame.draw.circle(surf, config.WHITE, (14, 14), 1)
        pygame.draw.circle(surf, config.WHITE, (18, 14), 1)
        
        pygame.draw.ellipse(surf, config.DARK_PINK, (14, 18, 4, 2))
        pygame.draw.arc(surf, config.DARK_PINK, (12, 18, 8, 4), 0.2, 2.9, 1)
        
        pygame.draw.circle(surf, config.WHITE, (10, 28), 3)
        pygame.draw.circle(surf, config.WHITE, (22, 28), 3)
        
        self.image.blit(surf, (0, 0))
        if not self.facing_right:
            self.image = pygame.transform.flip(self.image, True, False)

    def update(self, platforms):
        keys = pygame.key.get_pressed()
        self.vel_x = 0
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -config.PLAYER_SPEED
            if self.facing_right:
                self.facing_right = False
                self._draw_bunny()
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = config.PLAYER_SPEED
            if not self.facing_right:
                self.facing_right = True
                self._draw_bunny()
        
        self.vel_y += config.GRAVITY
        
        if self.vel_y > 15:
            self.vel_y = 15
        
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
        if self.rect.right < 0:
            self.rect.left = config.SCREEN_WIDTH
        elif self.rect.left > config.SCREEN_WIDTH:
            self.rect.right = 0
        
        self.on_ground = False
        if self.vel_y > 0:
            for platform in platforms:
                if self._check_platform_collision(platform):
                    if platform.is_thunder:
                        return "thunder"
                    self.rect.bottom = platform.rect.top
                    self.vel_y = config.JUMP_FORCE
                    self.on_ground = True
                    break
        
        return None

    def _check_platform_collision(self, platform):
        if not self.rect.colliderect(platform.rect):
            return False
        
        bottom_before = self.rect.bottom - self.vel_y
        if bottom_before <= platform.rect.top:
            return True
        return False

    def get_offset_y(self, threshold=config.SCREEN_HEIGHT // 2):
        if self.rect.top < threshold:
            return threshold - self.rect.top
        return 0

    def move_down(self, offset):
        self.rect.y += offset

    def is_off_screen(self):
        return self.rect.top > config.SCREEN_HEIGHT
