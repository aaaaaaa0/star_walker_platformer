import pygame
from config.settings import *
from model.world import World
from model.player import Player
from model.game_state import GameState
from view.renderer import Renderer
from controller.input_handler import InputHandler


world_data = [
    [9, 9, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 0, 0, 0, 0, 0, 0, 1],
    [1, 2, 0, 0, 7, 0, 0, 7, 0, 3, 0, 7, 0, 0, 0, 0, 0, 0, 4, 4, 4, 0, 0, 7, 0, 0, 0, 1],
    [1, 0, 5, 5, 0, 2, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 0, 0, 4, 0, 4, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 7, 0, 7, 0, 7, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 2, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 2, 2, 2, 6, 6, 6, 6, 6, 6, 6, 1],
    [1, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]  

class GameController:
    def __init__(self):
        pygame.init()
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.mixer.init()

        self.screen = pygame.display.set_mode((VIRTUAL_WIDTH, VIRTUAL_HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("Star Walker")
        self.clock = pygame.time.Clock()

        self.state = GameState()
        self.world = World(world_data)
        self.player = Player(100, VIRTUAL_HEIGHT - 150)
        self.renderer = Renderer()
        self.main_menu = True
        from model.entities import Star
        self.world.star_group.add(Star(TILE_SIZE//2, TILE_SIZE//2)) #звезда для счёта

    def reset(self):
        self.world = World(world_data)
        self.player = Player(100, VIRTUAL_HEIGHT - 150)
        self.state = GameState()
        from model.entities import Star
        self.world.star_group.add(Star(TILE_SIZE//2, TILE_SIZE//2))
        self.main_menu = False

        
    def run(self):
        while True:
            self.clock.tick(FPS)

            resize = InputHandler.handle_events()
            if resize:
                self.screen = pygame.display.set_mode(resize, pygame.RESIZABLE)

            start_click, exit_click, restart_click = self.renderer.draw(
                self.screen, self.world, self.player, self.state, self.main_menu
            )

            if self.main_menu:
                if exit_click:
                    pygame.quit()
                    exit()
                if start_click:
                    self.main_menu = False

            else:
                if self.state.game_over == 0:
                    self.world.update()
                    self.player.update(self.world, self.state)
                elif restart_click:
                    self.reset()

            pygame.display.flip()
