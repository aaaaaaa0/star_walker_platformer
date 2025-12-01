import pygame
from config.settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.reset(x, y)

    def reset(self, x, y):
        self.images_right = [pygame.transform.scale(load_image(f"c{i}.png"), (40, 80)) for i in range(1, 5)]
        self.images_left = [pygame.transform.flip(img, True, False) for img in self.images_right]
        self.dead_image = load_image("ghost.png")
        self.index = 0
        self.image = self.images_right[0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = self.image.get_width()
        self.height = self.image.get_height()

        self.vel_y = 0
        self.jumped = False
        self.direction = 1
        self.in_air = True
        self.counter = 0

    def update(self, world, game_state):
        if game_state.game_over != 0:
            return

        dx = dy = 0
        key = pygame.key.get_pressed()

        # Управление
        if key[pygame.K_SPACE] and not self.jumped and not self.in_air:
            load_sound("jump.mp3").play()
            self.vel_y = -15
            self.jumped = True
        if not key[pygame.K_SPACE]:
            self.jumped = False

        if key[pygame.K_LEFT]:
            dx -= 5
            self.direction = -1
            self.counter += 1
        if key[pygame.K_RIGHT]:
            dx += 5
            self.direction = 1
            self.counter += 1
        if not key[pygame.K_LEFT] and not key[pygame.K_RIGHT]:
            self.counter = 0
            self.index = 0

        # Анимация ходьбы
        if self.counter > 5:
            self.counter = 0
            self.index = (self.index + 1) % 4
            self.image = self.images_right[self.index] if self.direction > 0 else self.images_left[self.index]

        # Гравитация
        self.vel_y += 1
        if self.vel_y > 10: self.vel_y = 10
        dy += self.vel_y

        # Коллизии с тайлами и платформами
        self.in_air = True
        for tile in world.tile_list:
            if tile[1].colliderect(self.rect.x + dx, self.rect.y, self.width, self.height):
                dx = 0
            if tile[1].colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
                if self.vel_y < 0:
                    dy = tile[1].bottom - self.rect.top
                    self.vel_y = 0
                elif self.vel_y >= 0:
                    dy = tile[1].top - self.rect.bottom
                    self.vel_y = 0
                    self.in_air = False

        # Движущиеся платформы
        for platform in world.platform_group:
            if platform.rect.colliderect(self.rect.x + dx, self.rect.y, self.width, self.height):
                dx = 0
            if platform.rect.colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
                if self.vel_y >= 0:
                    dy = platform.rect.top - self.rect.bottom
                    self.vel_y = 0
                    self.in_air = False
                    self.rect.x += platform.move_direction * platform.move_x

        # Проверка смерти/победы
        if pygame.sprite.spritecollide(self, world.enemy_group, False) or \
           pygame.sprite.spritecollide(self, world.water_group, False):
            game_state.end_game(-1)
            load_sound("game_over.mp3").play()

        if pygame.sprite.spritecollide(self, world.exit_group, False):
            game_state.end_game(1)
            load_sound("game_won.wav").play()

        if pygame.sprite.spritecollide(self, world.star_group, True):
            game_state.add_score()
            load_sound("star.mp3").play()

        # Применение движения
        self.rect.x += dx
        self.rect.y += dy

        # Game Over анимация
        if game_state.game_over == -1:
            self.image = self.dead_image
            self.rect.y += 5
        elif game_state.game_over == 1:
            self.image = self.images_right[0]