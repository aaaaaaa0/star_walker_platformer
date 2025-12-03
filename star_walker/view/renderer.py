import pygame
from config.settings import *
from view.ui import draw_text, Button

class Renderer:
    def __init__(self):
        self.game_surface = pygame.Surface((VIRTUAL_WIDTH, VIRTUAL_HEIGHT))
        self.bg = load_image("sky.png")
        self.moon = load_image("moon.png")
        self.font_big = pygame.font.SysFont('comicsansms', 65)
        self.font_small = pygame.font.SysFont('comicsansms', 20)

        self.start_btn = Button(VIRTUAL_WIDTH // 2 - 250, VIRTUAL_HEIGHT // 2 + 50, load_image("start.png"))
        self.exit_btn = Button(VIRTUAL_WIDTH // 2 + 250, VIRTUAL_HEIGHT // 2 + 50, load_image("exit.png"))
        self.restart_btn = Button(VIRTUAL_WIDTH // 2, VIRTUAL_HEIGHT // 2 + 100, load_image("restart.png"))

    def draw(self, screen, world, player, state, main_menu):
        screen_size = screen.get_size()
        self.game_surface.fill((0, 0, 0))
        self.game_surface.blit(self.bg, (0, 0))
        self.game_surface.blit(self.moon, (1200, 100))

        start_clicked = False
        exit_clicked = False
        restart_clicked = False

        if main_menu:
            draw_text(self.game_surface, "STAR WALKER", self.font_big, WHITE, (VIRTUAL_WIDTH // 2) - 230, VIRTUAL_HEIGHT // 3 - 50)
            #draw_text(self.game_surface, f"HIGH SCORE: {state.high_score}", self.font_small, WHITE, (VIRTUAL_WIDTH // 2) - 80, VIRTUAL_HEIGHT // 3 + 50)
            start_clicked = self.start_btn.draw(self.game_surface, screen_size)
            exit_clicked = self.exit_btn.draw(self.game_surface, screen_size)
        else:
            world.draw(self.game_surface)
            world.enemy_group.draw(self.game_surface)
            world.platform_group.draw(self.game_surface)
            world.water_group.draw(self.game_surface)
            world.star_group.draw(self.game_surface)
            world.exit_group.draw(self.game_surface)

            self.game_surface.blit(player.image, player.rect)
            draw_text(self.game_surface, f"X {state.score}", self.font_small, WHITE, TILE_SIZE - 10, 10)

            if state.game_over != 0:
                heigh = (VIRTUAL_HEIGHT // 2) - 90
                if state.game_over == 1:
                    text = 'YOU WIN!'
                    color = WHITE
                    width = (VIRTUAL_WIDTH // 2) - 170
                else:
                    text = 'GAME OVER!'
                    color = RED
                    width = (VIRTUAL_WIDTH // 2) - 190
                draw_text(self.game_surface, text, self.font_big, color, width, heigh)
                restart_clicked = self.restart_btn.draw(self.game_surface, screen_size)

        scaled = pygame.transform.scale(self.game_surface, screen_size)         # масштабирование и вывод на экран
        screen.blit(scaled, (0, 0))

        return start_clicked, exit_clicked, restart_clicked