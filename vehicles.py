import pygame
import math

from groups import vehicle_group
from settings import *
from weapons import Gun
from functions import angle_to_target



vehicle_list = [
    "images\spaceships\AssaultboatB.png",
    "images\spaceships\BattleshipC.png",
]
class Vehicle(pygame.sprite.Sprite):
    def __init__(self, groups=vehicle_group, model="basic", start_pos=(SCREEN_SIZES[0]//2,SCREEN_SIZES[1]//2)):
        super().__init__(groups)
        self.pos = start_pos
        self.model = model

        self.speed = 0  # Karakterin hızı
        self.current_angle = 0  # Karakterin açısı
        self.angular_velocity = 0  # Karakterin dönüş hızı
        self.max_speed = 5  # Maksimum hız


        if self.model == "basic":
            self.max_speed=10
            self.original_image = pygame.image.load("images\spaceships\BattleshipC.png").convert_alpha()  # Orijinal resim
        self.image = self.original_image.copy()    # Döndürülmüş resim (ilk başta orijinal resim ile aynı)
        self.rect = self.image.get_rect(center = self.pos)
        # Cache for rotated images
        self._rotation_cache = {}
        self._last_angle = None



    def acceleration(self):
        pass

    def brake(self):
        pass




    def movement(self):
        keys = pygame.key.get_pressed()

        # Hız kontrolü
        if keys[pygame.K_w]:
            self.speed = min(self.max_speed, self.speed + 0.1)  # Hızı artır
        elif keys[pygame.K_s]:
            self.speed = max(-self.max_speed/4, self.speed - 0.1)  # Hızı azalt
        else:
            self.speed *= 0.9  # Yavaş yavaş durma

        # Yön değiştirme kontrolü
        if keys[pygame.K_a]:
            self.angular_velocity = 1  # Dönüş hızını ayarla
        elif keys[pygame.K_d]:
            self.angular_velocity = -1  # Dönüş hızını ayarla
        else:
            self.angular_velocity = 0

        self.current_angle += self.angular_velocity

        # Karakterin konumunu güncelle
        self.rect.x += self.speed * math.cos(math.radians(self.current_angle))
        self.rect.y -= self.speed * math.sin(math.radians(self.current_angle))  # Ekranda yukarıya doğru gittiği için "-" işareti kullanıldı

        # Ekran sınırlarını kontrol et
        self.rect.x = max(0, min(self.rect.x, MAP_SIZES[0] - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, MAP_SIZES[1] - self.rect.height))

        # Cache rotated images
        angle_key = round(self.current_angle)
        if angle_key != self._last_angle:
            if angle_key not in self._rotation_cache:
                self._rotation_cache[angle_key] = pygame.transform.rotate(self.original_image, self.current_angle)
            self.image = self._rotation_cache[angle_key]
            self.rect = self.image.get_rect(center=self.rect.center)
            self._last_angle = angle_key


    def update(self):
        self.movement()



class Vehicle_With_Guns(Vehicle):
    def __init__(self, groups=vehicle_group, type="basic"):
        super().__init__(groups)
        if type == "basic":
            self.original_image = pygame.image.load("images\spaceships\BattleshipC.png").convert_alpha()  # Orijinal resim
        self.image = self.original_image.copy()    # Döndürülmüş resim (ilk başta orijinal resim ile aynı)
        self.rect = self.image.get_rect(center = self.pos)
        self.mask = pygame.mask.from_surface(self.original_image)
        """BİR GEMİ ENVANTERİ YAPMAK İYİ OLUR."""
        #ATTACHMENTS--------------------------------
        #WEAPONS
        self.guns = []
        self.gun_locations = [
            pygame.math.Vector2(-100,50),
            pygame.math.Vector2(-100,-50),
            pygame.math.Vector2(0,50),
            pygame.math.Vector2(0,-50),
            pygame.math.Vector2(+100,50),
            pygame.math.Vector2(+100,-50)]
        self.locate_the_guns()
        

    def locate_the_guns(self):
        for location in self.gun_locations:
            distance = location
            self.gun = Gun(
                pos=self.rect.center-distance,
                distance=distance.length(),
                pivot_point=self.rect.center, 
                type="machine_gun")
            self.guns.append(self.gun)


    def functions_of_guns(self):
        self.mouse_pos = pygame.mouse.get_pos()

        for gun in self.guns:
            gun.rotate_with_parent(self.current_angle, self.rect.center)
            gun.rotate_to_mouse(self.mouse_pos)
            if pygame.mouse.get_pressed()[0]:
                gun.fire(self.mouse_pos, type="square_bullet")


    def update(self):
        self.movement()
        self.functions_of_guns()


