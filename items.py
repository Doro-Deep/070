import pygame
import random
import config

class Carrot(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = config.CARROT_WIDTH
        self.height = config.CARROT_HEIGHT
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.anim_frame = 0
        self.anim_counter = 0
        self.float_offset = 0
        self._draw_carrot()

    def _draw_carrot(self):
        self.image.fill((0, 0, 0, 0))
        surf = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        points = [
            (self.width // 2, self.height),
            (self.width // 2 - 6, 8),
            (self.width // 2 + 6, 8)
        ]
        pygame.draw.polygon(surf, config.ORANGE, points)
        pygame.draw.polygon(surf, (255, 160, 30), [(self.width // 2, self.height - 5), (self.width // 2 - 3, 12), (self.width // 2 + 3, 12)])
        
        pygame.draw.lines(surf, config.GREEN, False, [(self.width // 2, 10), (self.width // 2 - 4, 2)], 2)
        pygame.draw.lines(surf, config.GREEN, False, [(self.width // 2, 10), (self.width // 2 + 4, 2)], 2)
        pygame.draw.lines(surf, (70, 180, 70), False, [(self.width // 2, 10), (self.width // 2, 0)], 2)
        
        self.image.blit(surf, (0, int(self.float_offset)))

    def update_animation(self):
        self.anim_counter += 1
        if self.anim_counter >= 8:
            self.anim_counter = 0
            self.anim_frame = (self.anim_frame + 1) % 8
            self.float_offset = (self.anim_frame % 4) * 0.5
            if self.anim_frame >= 4:
                self.float_offset = 2.0 - self.float_offset
            self._draw_carrot()

    def move_down(self, offset):
        self.rect.y += offset

    def is_off_screen(self):
        return self.rect.top > config.SCREEN_HEIGHT

def try_spawn_carrot(platform):
    if random.random() < config.CARROT_CHANCE and not platform.is_thunder:
        x = platform.rect.centerx - config.CARROT_WIDTH // 2
        y = platform.rect.top - config.CARROT_HEIGHT - 5
        return Carrot(x, y)
    return None
