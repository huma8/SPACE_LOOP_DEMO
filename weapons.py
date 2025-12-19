import pygame

from groups import projectile_group, weapon_group
from settings import *
from functions import angle_to_target



vehicle_gun_list = [
    "images\weapons\\vehicle\\turret_04_mk1.png",
]
character_gun_list = [
    "images\weapons\\character\\",
]
class Gun(pygame.sprite.Sprite):
    def __init__(self, pos:tuple, distance:float, pivot_point, type="gun_type", groups=weapon_group):
        super().__init__(groups)
        self.pos = pos
        self.distance = distance
        self.pivot = pivot_point
        self.type = type
        #resimler
        self.original_image = pygame.image.load(r"images\weapons\vehicle\rocket animated.png").convert_alpha()
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=self.pos)
        self.mask = pygame.mask.from_surface(self.image)



        """BUNLARIN MANTIĞINI KAVRA"""
        # calculate the initial direction vector
        self.direction = pygame.math.Vector2(self.pivot - self.pos).normalize()


    def rotate_with_parent(self, rotation_angle, pivot_point):
        # calculate the new position of the gun
        self.pos = pivot_point + self.distance * self.direction.rotate(-rotation_angle)
        # rotate the gun image
        self.image = pygame.transform.rotate(self.image, rotation_angle)
        self.rect = self.image.get_rect(center=self.pos)


    def rotate_to_mouse(self, turn_to_pos):
        self.rotate_angle = angle_to_target(self.rect, turn_to_pos)
        self.image = pygame.transform.rotate(self.original_image, self.rotate_angle)
        self.rect = self.image.get_rect(center=self.rect.center)
        #EN ÖNEMLİLERİNDEN!!! BUNU YAPMAZSAN RESMİN KONUMU BOZULACAKTIR.
        #THRUSTER VE GEMİ EKLENTİLERİNE ÇÖZÜM. GÜNCELLENİR GÜNCELLENMEZ ESKİ KONUMUNA GİDECEK


    def fire(self, target, type="go"):
        if type == "default_bullet":
            speed=1
        if type == "square_bullet":
            speed=5
        if type == "triangle_bullet":
            speed=10
        else:
            speed=15
            
        Projectile(start_pos=self.rect.center, target_pos=target, speed=speed, type=type)



class Projectile(pygame.sprite.Sprite):
    def __init__(self, start_pos, target_pos, speed, type="square"):
        super().__init__(projectile_group)
        self.pos = start_pos
        self.target = target_pos
        self.speed = speed
        self.type = type
        self.bullet_life_time = 2000
        self.spawn_time = pygame.time.get_ticks()
        self.damage = 25  # Add damage property

        self.vector = pygame.math.Vector2(self.target) - pygame.math.Vector2(self.pos)
        self.distance = self.vector.length()
        self.angle = self.vector.angle_to(target_pos)

        self.image = pygame.Surface(size=(4,2))
        self.image = pygame.transform.rotate(self.image, self.angle)
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)
        self.image.fill(COLORS["red"])

    def movement(self):
        if self.distance > self.speed:
            vector = self.vector.normalize() * self.speed
            self.pos += vector
            self.rect.center = self.pos
        else:
            self.kill()

        if pygame.time.get_ticks() - self.spawn_time > self.bullet_life_time:
            self.kill()

    def check_border_out(self):
        if (self.rect.centerx > MAP_SIZES[0] + 50 or -50 > self.rect.centerx or
            self.rect.centery > MAP_SIZES[1] + 50 or -50 > self.rect.centery):
            self.kill()

    def update(self):
        self.movement()
        self.check_border_out()
