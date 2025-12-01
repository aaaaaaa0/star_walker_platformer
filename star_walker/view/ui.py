
# view/ui.py
import pygame
from config.settings import *

class Button:
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect(center=(x, y))
        self.clicked = False

    def draw(self, surface, screen_size):
        action = False
        pos = pygame.mouse.get_pos()
        # Переводим мышь в виртуальные координаты
        virtual_pos = (
            pos[0] * VIRTUAL_WIDTH / screen_size[0],
            pos[1] * VIRTUAL_HEIGHT / screen_size[1]
        )
        if self.rect.collidepoint(virtual_pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                action = True
                self.clicked = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        # Рисуем на виртуальной поверхности по виртуальным координатам
        surface.blit(self.image, self.rect)
        return action

def draw_text(surface, text, font, color, x, y):
    img = font.render(text, True, color)
    surface.blit(img, (x, y))