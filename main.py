import pygame
import random
import sys

import config
from player import Player
from platforms import Platform, generate_platform, generate_initial_platforms
from items import Carrot, try_spawn_carrot
from score import ScoreManager
from utils import draw_text, ParticleSystem, spawn_collect_effect, spawn_death_effect

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_caption("云朵弹跳乐园")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu"
        
        self.score_manager = ScoreManager()
        self.particle_system = ParticleSystem()
        
        self.highest_y = 0
        self.total_distance = 0
        
        self._init_game_objects()

    def _init_game_objects(self):
        self.player = Player(config.SCREEN_WIDTH // 2 - 16, config.SCREEN_HEIGHT - 120)
        self.platforms = generate_initial_platforms()
        self.carrots = []
        
        for platform in self.platforms:
            carrot = try_spawn_carrot(platform)
            if carrot:
                self.carrots.append(carrot)
        
        self.highest_y = self.player.rect.top
        self.total_distance = 0

    def _reset_game(self):
        self.score_manager.reset()
        self.particle_system = ParticleSystem()
        self._init_game_objects()
        self.state = "playing"

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.state == "menu":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        self._reset_game()
                elif self.state == "gameover":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        self._reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "menu"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.state == "menu":
                        self._reset_game()
                    elif self.state == "gameover":
                        self._reset_game()

    def _update(self):
        if self.state != "playing":
            self.particle_system.update()
            return

        thunder_hit = self.player.update(self.platforms)
        
        if thunder_hit:
            spawn_death_effect(self.player.rect.centerx, self.player.rect.centery, self.particle_system)
            self.score_manager.reset()
            self.state = "gameover"
            return

        offset = self.player.get_offset_y()
        if offset > 0:
            self.total_distance += offset
            self.score_manager.add_distance(offset)
            
            self.player.move_down(offset)
            
            for platform in self.platforms[:]:
                platform.move_down(offset)
                if platform.is_off_screen():
                    self.platforms.remove(platform)
            
            for carrot in self.carrots[:]:
                carrot.move_down(offset)
                if carrot.is_off_screen():
                    self.carrots.remove(carrot)

            top_platform_y = min(p.rect.top for p in self.platforms) if self.platforms else 0
            while top_platform_y > -100:
                gap = random.randint(config.MIN_CLOUD_GAP, config.MAX_CLOUD_GAP)
                new_y = top_platform_y - gap
                new_platform = generate_platform(new_y, self.score_manager.get_score())
                self.platforms.append(new_platform)
                
                carrot = try_spawn_carrot(new_platform)
                if carrot:
                    self.carrots.append(carrot)
                
                top_platform_y = new_y

        for platform in self.platforms:
            platform.update_animation()
        
        for carrot in self.carrots[:]:
            carrot.update_animation()
        
        for carrot in self.carrots[:]:
            if pygame.sprite.collide_rect(self.player, carrot):
                self.carrots.remove(carrot)
                self.score_manager.add_score(config.CARROT_SCORE)
                spawn_collect_effect(carrot.rect.centerx, carrot.rect.centery, self.particle_system)

        self.particle_system.update()

        if self.player.is_off_screen():
            self.score_manager.reset()
            self.state = "gameover"

    def _draw(self):
        self.screen.fill(config.SKY_BLUE)
        
        if self.state == "menu":
            self._draw_menu()
        elif self.state == "playing":
            self._draw_game()
        elif self.state == "gameover":
            self._draw_gameover()
        
        self.particle_system.draw(self.screen)
        pygame.display.flip()

    def _draw_menu(self):
        draw_text(self.screen, "云朵弹跳乐园", 48, config.SCREEN_WIDTH // 2, 150, config.WHITE, True)
        draw_text(self.screen, f"最高分: {self.score_manager.get_high_score()}", 28, config.SCREEN_WIDTH // 2, 220, config.YELLOW, True)
        draw_text(self.screen, "按 空格键 或 回车 开始游戏", 24, config.SCREEN_WIDTH // 2, 350, config.WHITE, True)
        draw_text(self.screen, "方向键 或 A/D 控制移动", 20, config.SCREEN_WIDTH // 2, 420, config.LIGHT_BLUE, True)
        draw_text(self.screen, "收集胡萝卜，避开雷云！", 20, config.SCREEN_WIDTH // 2, 450, config.ORANGE, True)

    def _draw_game(self):
        for platform in self.platforms:
            self.screen.blit(platform.image, platform.rect)
        
        for carrot in self.carrots:
            self.screen.blit(carrot.image, carrot.rect)
        
        self.screen.blit(self.player.image, self.player.rect)
        
        draw_text(self.screen, f"分数: {self.score_manager.get_score()}", 28, 10, 10, config.WHITE)
        draw_text(self.screen, f"最高: {self.score_manager.get_high_score()}", 22, 10, 40, config.YELLOW)

    def _draw_gameover(self):
        for platform in self.platforms:
            self.screen.blit(platform.image, platform.rect)
        
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        self.screen.blit(overlay, (0, 0))
        
        is_new = self.score_manager.is_new_high_score()
        
        draw_text(self.screen, "游戏结束", 48, config.SCREEN_WIDTH // 2, 180, config.RED, True)
        
        if is_new:
            draw_text(self.screen, "新纪录！", 36, config.SCREEN_WIDTH // 2, 240, config.YELLOW, True)
        
        draw_text(self.screen, f"本次得分: {self.score_manager.get_high_score()}", 32, config.SCREEN_WIDTH // 2, 290, config.WHITE, True)
        draw_text(self.screen, f"最高分: {self.score_manager.get_high_score()}", 28, config.SCREEN_WIDTH // 2, 340, config.YELLOW, True)
        
        draw_text(self.screen, "按 空格键 或 回车 再玩一次", 22, config.SCREEN_WIDTH // 2, 420, config.WHITE, True)
        draw_text(self.screen, "按 ESC 返回菜单", 20, config.SCREEN_WIDTH // 2, 460, config.LIGHT_BLUE, True)

    def run(self):
        while self.running:
            self._handle_events()
            self._update()
            self._draw()
            self.clock.tick(config.FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
