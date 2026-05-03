import pygame
import random
import config

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, is_thunder=False):
        super().__init__()
        self.width = config.CLOUD_WIDTH
        self.height = config.CLOUD_HEIGHT
        self.is_thunder = is_thunder
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.anim_frame = 0
        self.anim_counter = 0
        self._draw_cloud()

    def _draw_cloud(self):
        self.image.fill((0, 0, 0, 0))
        surf = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        if self.is_thunder:
            color = config.DARK_GRAY
            highlight = config.GRAY
        else:
            color = config.WHITE
            highlight = config.LIGHT_BLUE
        
        pygame.draw.ellipse(surf, color, (10, 4, 60, 14))
        pygame.draw.ellipse(surf, color, (5, 2, 30, 12))
        pygame.draw.ellipse(surf, color, (45, 2, 30, 12))
        
        pygame.draw.ellipse(surf, highlight, (12, 3, 25, 8))
        
        if self.is_thunder:
            if self.anim_frame % 2 == 0:
                self._draw_lightning(surf)
        
        self.image.blit(surf, (0, 0))

    def _draw_lightning(self, surf):
        points = [(40, 2), (45, 8), (42, 8), (48, 16), (40, 9), (43, 9)]
        pygame.draw.lines(surf, config.YELLOW, False, points, 2)
        pygame.draw.lines(surf, config.WHITE, False, points, 1)

    def update_animation(self):
        self.anim_counter += 1
        if self.anim_counter >= 30:
            self.anim_counter = 0
            self.anim_frame = (self.anim_frame + 1) % 4
            if self.is_thunder:
                self._draw_cloud()

    def move_down(self, offset):
        self.rect.y += offset

    def is_off_screen(self):
        return self.rect.top > config.SCREEN_HEIGHT

def generate_platform(y, score):
    x = random.randint(0, config.SCREEN_WIDTH - config.CLOUD_WIDTH)
    thunder_chance = min(config.THUNDER_CLOUD_CHANCE + score * 0.00005, 0.35)
    is_thunder = random.random() < thunder_chance
    return Platform(x, y, is_thunder)

def generate_initial_platforms():
    platforms = []
    y = config.SCREEN_HEIGHT - 80
    platforms.append(Platform(config.SCREEN_WIDTH // 2 - config.CLOUD_WIDTH // 2, y, False))
    y -= config.INITIAL_CLOUD_GAP
    
    while y > -100:
        platforms.append(generate_platform(y, 0))
        y -= random.randint(config.MIN_CLOUD_GAP, config.MAX_CLOUD_GAP)
    
    return platforms
