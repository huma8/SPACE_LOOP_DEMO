import pygame
import random

from groups import meteoral_group
from settings import *



class Container(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        self.groups = groups  # Grupları saklama

    def set_position(self, new_pos):
        self.rect.center = new_pos

    def set_image(self, image_path):
        if image_path:
            self.original_image = pygame.image.load(r"{}".format(image_path)).convert_alpha()
            self.image = self.original_image.copy()
            self.rect = self.image.get_rect(center=self.pos)



#Meteor Hareketlerine Uğraş Biraz Daha
class Meteor(pygame.sprite.Sprite):
    def __init__(self, groups=meteoral_group):
        super().__init__(groups)
        self.original_image = pygame.image.load("images\mines\mine_1.png").convert_alpha()  # Orijinal resim
        self.image = self.original_image.copy()    # Döndürülmüş resim (ilk başta orijinal resim ile aynı)
        self.rect = self.image.get_rect()
        self.rect.centerx = random.randint(0, MAP_SIZES[0])
        self.rect.centery = random.randint(0, MAP_SIZES[1])

        # Fiziksel Özellikler
        self.speed = int(random.random() * 5)
        self.direction_vector = pygame.math.Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
        self.direction_vector.normalize()

        self.rotation_direction = random.choice([-1, 0, 1])
        self.rotation_amount = int(random.random() * 5)
        self.rotation_speed = int(random.random() * self.rotation_direction * self.rotation_amount)
        self.rotation_angle = 0
        
        # Breakable properties
        self.health = 100
        self.material_type = "iron"
        self.material_amount = random.randint(1, 3)

    def take_damage(self, damage=25):
        self.health -= damage
        if self.health <= 0:
            return self.break_apart()
        return None
    
    def break_apart(self):
        # Return material dropped
        material_drop = (self.material_type, self.material_amount)
        self.kill()
        return material_drop

    def rotation(self):
        if self.rotation_speed != 0:
            self.rotation_angle += self.rotation_speed
        self.image = pygame.transform.rotate(self.original_image, self.rotation_angle)

    def check_border_out(self):
        if (self.rect.right < 50 or self.rect.left > MAP_SIZES[0] - 50 or
            self.rect.top < 50 or self.rect.bottom > MAP_SIZES[1] - 50):
            self.kill()

    def movement(self):
        self.rect.center += self.direction_vector * self.speed
        self.rect = self.image.get_rect(center=self.rect.center)

    def update(self):

        self.rotation()
        self.movement()
        self.check_border_out()


mine_list = [
    "images\mines\mine_1.png",
    "images\mines\mine_2.png"
]
class Mine(Meteor):
    def __init__(self, groups=meteoral_group):
        super().__init__(groups)
        self.original_image = pygame.image.load(r"{}".format(random.choice(mine_list))).convert_alpha()
        self.mask = pygame.mask.from_surface(self.original_image)
        self.material_type = random.choice(["iron", "copper"])
        self.health = 75


asteroid_list = [
    "images\\asteroids\\asteroid_1.png",
    "images\\asteroids\\asteroid_2.png",
    "images\\asteroids\\asteroid_3.png",
    "images\\asteroids\\asteroid_4.png",
    "images\\asteroids\\asteroid_5.png"
]
class Asteroid(Meteor):
    def __init__(self, groups=meteoral_group):
        super().__init__(groups)
        self.original_image = pygame.image.load(r"{}".format(random.choice(asteroid_list))).convert_alpha()
        self.mask = pygame.mask.from_surface(self.original_image)
        self.material_type = random.choice(["iron", "copper", "gold", "crystal"])
        self.health = 150
        self.material_amount = random.randint(2, 5)


