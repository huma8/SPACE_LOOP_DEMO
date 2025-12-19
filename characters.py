import pygame

from groups import all_sprites, player_group, character_group
from settings import *
from functions import *
from weapons import Gun
from objects import Container
from effects import Animate






"""
        #MASKLARIN COLLISION        #ana çarpışan   #çarpıştığı grup    #silinsin mi   #çarpışma türü
        #iki kademeli   bilgisayarı yormaz kareye girdimi hesaba başlar
        if pygame.sprite.groupcollide(self.projectile_group, self.meteoral_group, False, False):
            if pygame.sprite.groupcollide(self.projectile_group, self.meteoral_group, True, False, pygame.sprite.collide_mask):
                print("mask oldu")

        #Mermiler neden yok olmuyor.
"""






class Character(Container):
    def __init__(self, *groups, name=None, pos=None, image=None):
        super().__init__(*groups)
        self.name = name
        self.pos = pos
        self.set_image(image)

    

    def movement(self):
        pass

    def action(self):
        pass
        


class Player(Character):
    def __init__(self,
                 groups=(player_group,all_sprites),
                 name="Kahraman",
                 start_pos=pygame.math.Vector2(SCREEN_SIZES[0]/2,SCREEN_SIZES[1]/2) ) -> None:
        super().__init__(*groups, pos=start_pos, image="images\character\pedestrian.png")
    
        self.name = "Player"
        self.weapons:list = ["machine_gun"]



        # PEDESTRIAN PHYSICS
        self.map_gap = 10
        self.velocity = [0, 0]  # X ve Y eksenlerinde hız
        self.friction = 0.002  # Sürtünme katsayısı
        self.speed = 0.06
        


        # VEHICLE
        self.vehicle = None



        #WEAPONS
        self.guns = []
        self.gun_locations = [
            pygame.math.Vector2(20,15)]
        self.locate_the_guns()



    def locate_the_guns(self):
        for location in self.gun_locations:
            distance = location
            self.gun = Gun(
                pos=self.rect.center-distance,
                distance=distance.length(),
                pivot_point=self.rect.center, 
                type=self.weapons[0])
            self.guns.append(self.gun)



    #weapon ekle saldırılara. Mermiler silahın önünden çıksınlar.
    def player_attack(self, mouse_pos):
        for gun in self.guns:
            gun.fire(mouse_pos, type="square_bullet")

    def attack(self, mouse_pos):
        if self.vehicle:
            self.vehicle.attack(mouse_pos)

        else:
            self.player_attack(mouse_pos)



    def view_and_fire(self, mouse_pos, mouse_button):
        self.mouse_pos = mouse_pos
        self.current_rotation = angle_to_target(self.rect, self.mouse_pos)
        self.image = pygame.transform.rotate(self.original_image, self.current_rotation)
        self.rect = self.image.get_rect(center=self.rect.center)

        #Gun Rotation
        for gun in self.guns:
            gun.rotate_with_parent(self.current_rotation, self.rect.center)
            gun.rotate_to_mouse(mouse_pos)

        if mouse_button == (1, 0, 0):
            self.attack(mouse_pos)

        elif mouse_button == (0, 1, 0):
            print("orta")

        elif mouse_button == (0, 0, 1):
            Animate("boulder", self.mouse_pos)





    def get_in_vehicle(self, vehicle):
        self.vehicle = vehicle


    def get_out_vehicle(self):
        self.vehicle = None



    """EKLENECEK
    def dash(self):
        #karakter yeteneği.
        pass

    def invincible(self):
        pass

    def dodge(self):
        pass
    """



    # KARAKTER KONTROLU
    def player_movement(self, keys):
        if keys[pygame.K_a]:
            self.velocity[0] -= self.speed
        if keys[pygame.K_d]:
            self.velocity[0] += self.speed
        if keys[pygame.K_w]:
            self.velocity[1] -= self.speed
        if keys[pygame.K_s]:
            self.velocity[1] += self.speed

        # Sürtünme uygula
        self.velocity[0] *= (1 - self.friction)
        self.velocity[1] *= (1 - self.friction)

        if self.rect.left > 0 and self.rect.right < MAP_SIZES[0]:
            self.rect.x += self.velocity[0]
        if self.rect.top > 0 and self.rect.bottom < MAP_SIZES[1]:
            self.rect.y += self.velocity[1]



    def movement(self, keys):
        if self.vehicle:
            self.vehicle.movement(keys)
        else:
            self.player_movement(keys)



    def map_border_collision(self):
        if self.rect.left < self.map_gap:
            self.rect.left = self.map_gap
            self.velocity[0] = 0

        elif self.rect.right > MAP_SIZES[0] - self.map_gap:
            self.rect.right = MAP_SIZES[0] - self.map_gap
            self.velocity[0] = 0

        if self.rect.top < self.map_gap:
            self.rect.top = self.map_gap
            self.velocity[1] = 0

        elif self.rect.bottom > MAP_SIZES[1] - self.map_gap:
            self.rect.bottom = MAP_SIZES[1] - self.map_gap
            self.velocity[1] = 0



    def update(self):
        #herhangi bir argüman gerektirmiyor zaten.
        self.map_border_collision()
        


    def custom_update(self, *args):
        self.movement(keys=args[0])
        self.view_and_fire(mouse_pos=args[1], mouse_button=args[2])
        # Oyuncu için özel güncelleme işlevi



#friend = Character(all_sprites, character_group, name="ali", pos=pygame.Vector2(50,50), image="images\character\pedestrian.png")

#player = Player()
#player.custom_update(arg1, arg2) # Özel güncelleme işlevi çağrılır


