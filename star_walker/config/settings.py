import pygame
import os


TILE_SIZE = 50
VIRTUAL_WIDTH = 28 * TILE_SIZE   # 1400
VIRTUAL_HEIGHT = 14 * TILE_SIZE  # 700
FPS = 60

WHITE = (255, 255, 255)
RED = (255, 0, 0)

BASE_PATH = os.path.dirname(os.path.dirname(__file__))
ASSETS_PATH = os.path.join(BASE_PATH, "assets")

def load_image(name):
    return pygame.image.load(os.path.join(ASSETS_PATH, "img", name)).convert_alpha()

def load_sound(name):
    sound = pygame.mixer.Sound(os.path.join(ASSETS_PATH, "sound", name))
    sound.set_volume(0.5)
    return sound