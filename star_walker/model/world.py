import pygame
from config.settings import *
from model.entities import *

class World:
    def __init__(self, data):
        self.tile_list = []
        self.enemy_group = pygame.sprite.Group()
        self.platform_group = pygame.sprite.Group()
        self.water_group = pygame.sprite.Group()
        self.star_group = pygame.sprite.Group()
        self.exit_group = pygame.sprite.Group()

        frame_img = pygame.transform.scale(load_image("frame.png"), (TILE_SIZE, TILE_SIZE))
        snow_img = pygame.transform.scale(load_image("snow.png"), (TILE_SIZE, TILE_SIZE))
        black_img = pygame.transform.scale(load_image("black.png"), (TILE_SIZE, TILE_SIZE))

        for row_idx, row in enumerate(data):
            for col_idx, tile in enumerate(row):
                x = col_idx * TILE_SIZE
                y = row_idx * TILE_SIZE
                if tile == 1:
                    self.tile_list.append((frame_img, pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)))
                elif tile == 2:
                    self.tile_list.append((snow_img, pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)))
                elif tile == 3:
                    self.enemy_group.add(Enemy(x, y + 15))
                elif tile == 4:
                    self.platform_group.add(Platform(x, y, 1, 0))
                elif tile == 5:
                    self.platform_group.add(Platform(x, y, 0, 1))
                elif tile == 6:
                    self.water_group.add(Water(x, y + TILE_SIZE//2))
                elif tile == 7:
                    self.star_group.add(Star(x + TILE_SIZE//2, y + TILE_SIZE//2))
                elif tile == 8:
                    self.exit_group.add(Exit(x, y - TILE_SIZE//2))
                elif tile == 9:
                    self.tile_list.append((black_img, pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)))

    def update(self):
        self.enemy_group.update()
        self.platform_group.update()

    def draw(self, surface):
        for img, rect in self.tile_list:
            surface.blit(img, rect)