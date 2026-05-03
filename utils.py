import pygame
import random
import config

def draw_text(screen, text, size, x, y, color=config.WHITE, center=False):
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    screen.blit(text_surface, text_rect)

class Particle:
    def __init__(self, x, y, color, size=3, life=30):
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.life = life
        self.max_life = life
        self.vel_x = random.randint(-3, 3)
        self.vel_y = random.randint(-5, -1)

    def update(self):
        self.x += self.vel_x
        self.y += self.vel_y
        self.vel_y += 0.2
        self.life -= 1

    def draw(self, screen):
        if self.life > 0:
            alpha = int(255 * (self.life / self.max_life))
            surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surface, (*self.color, alpha), (self.size, self.size), self.size)
            screen.blit(surface, (int(self.x - self.size), int(self.y - self.size)))

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def spawn(self, x, y, color, count=10):
        for _ in range(count):
            self.particles.append(Particle(x, y, color))

    def update(self):
        for particle in self.particles[:]:
            particle.update()
            if particle.life <= 0:
                self.particles.remove(particle)

    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)

def spawn_collect_effect(x, y, particle_system):
    particle_system.spawn(x, y, config.ORANGE, 8)
    particle_system.spawn(x, y, config.YELLOW, 5)

def spawn_death_effect(x, y, particle_system):
    particle_system.spawn(x, y, config.RED, 15)
    particle_system.spawn(x, y, config.YELLOW, 10)
