import pygame
from settings import *


class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.width = SCREEN_WIDTH
        self.height = SCREEN_HEIGHT
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)


    def update(self, target):
        # Kameranın konumu
        self.x = target.rect.centerx - SCREEN_WIDTH / 2
        self.y = target.rect.centery - SCREEN_HEIGHT / 2

        # Kamerayı harita sınırları içinde tut
        self.x = max(0, min(self.x, MAP_WIDTH - SCREEN_WIDTH))
        self.y = max(0, min(self.y, MAP_HEIGHT - SCREEN_HEIGHT))


    def mouse_pos(self, mouse_pos):
        # Fare imlecinin konumunu al
        mouse_pos_x, mouse_pos_y = mouse_pos

        # Kameranın konumunu fare pozisyonuna ekleyerek gerçek harita üzerindeki fare pozisyonunu hesapla
        map_mouse_x = mouse_pos_x + self.x
        map_mouse_y = mouse_pos_y + self.y

        # Harita sınırlarını kontrol et
        map_mouse_x = max(0, min(MAP_WIDTH - 1, map_mouse_x))
        map_mouse_y = max(0, min(MAP_HEIGHT - 1, map_mouse_y))

        mouse = (map_mouse_x, map_mouse_y)

        return mouse


    """buraya çalış!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    def draw_to_screen(self):
        Menu.draw()
    """

