import pygame
from config.settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        img = load_image("enemy.png")
        self.image = pygame.transform.scale(img, (45,45))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.move_direction = 1
        self.move_counter = 0

    def update(self):
        self.rect.x += self.move_direction
        self.move_counter += 1
        if abs(self.move_counter) > 12:
            self.move_direction *= -1
            self.move_counter *= -1

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, move_x, move_y):
        super().__init__()
        img = load_image("platform.png")
        self.image = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE // 2))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.move_x = move_x
        self.move_y = move_y
        self.move_direction = 1
        self.move_counter = 0

    def update(self):
        self.rect.x += self.move_direction * self.move_x
        self.rect.y += self.move_direction * self.move_y
        self.move_counter += 1
        if abs(self.move_counter) > 50:
            self.move_direction *= -1
            self.move_counter *= -1

class Star(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        img = load_image("star.png")
        self.image = pygame.transform.scale(img, (TILE_SIZE//2, TILE_SIZE//2))
        self.rect = self.image.get_rect(center=(x, y))

class Water(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        img = load_image("water.png")
        self.image = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE // 2))
        self.rect = self.image.get_rect(topleft=(x, y))

class Exit(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        img = load_image("end.png")
        self.image = pygame.transform.scale(img, (TILE_SIZE, int(TILE_SIZE * 1.5)))
        self.rect = self.image.get_rect(topleft=(x, y))