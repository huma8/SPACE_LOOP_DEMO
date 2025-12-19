import pygame
import json

from groups import effects_group



"""DÖNGÜLÜ ANİMASYON
def animate(self):
    self.index += 1
    self.index %= len(self.list)  # Döngü oluşturmak için mod kullanın
"""



class Animate(pygame.sprite.Sprite):
    def __init__(self, name, pos, groups=effects_group):
        super().__init__(groups)
        self.pos = pos
        anim = self.check_name(name)
        self.name = anim["name"]
        self.list = anim["effect_list"]
        self.anim_speed = anim["animation_speed"]
        self.image_size = anim["image_size"]
        self.list_count = anim["image_count"]
        self.index = 0
        self.image = self.list[int(self.index)]             # image özelliği tanımlanıyor
        self.rect = self.image.get_rect()    # rect özelliği tanımlanıyor
        self.rect.center = self.pos
        self.rotation = 0


    def check_name(self, name):
        for i in range(len(all_animations)):
            if name == all_animations[i]["name"]:
                return all_animations[i]
        else:
            print("mevcut animasyonlar = ", end="")
            for i in range(len(all_animations)):
                print(all_animations[i]["name"], end=", ")


    def animate(self):
        self.index += self.anim_speed
        if self.index >= len(self.list):
            self.kill()
        else:
            self.image = self.list[int(self.index)]


    def update(self):
        self.animate()



class Spritesheet():
    def __init__(self, filename) -> None:
        self.filename = filename
        self.spritesheet = pygame.image.load(filename)  # Remove convert_alpha() here
        self.meta_data = self.filename.replace("png", "json")

        with open(self.meta_data) as f:
            self.data = json.load(f)

    def get_sprite(self, x, y, w, h):
        sprite = pygame.Surface((w,h), pygame.SRCALPHA)
        sprite.blit(self.spritesheet, (0,0), (x,y,w,h))
        return sprite.convert_alpha() if pygame.get_init() else sprite

    def parse_sprite(self, name):
        sprite = self.data["frames"][name]["frame"]
        x, y, w, h = sprite["x"], sprite["y"], sprite["w"], sprite["h"]
        image = self.get_sprite(x, y, w, h)
        return image



all_animations = []



#RED_DAMAGE
damage_red_sprite = Spritesheet("spritesheets\damage_red_sprite.png")
damage_red_sprite_effect = [
    damage_red_sprite.parse_sprite("red_damage_1-0"),
    damage_red_sprite.parse_sprite("red_damage_1-1"),
    damage_red_sprite.parse_sprite("red_damage_1-2"),
    damage_red_sprite.parse_sprite("red_damage_1-3"),
    damage_red_sprite.parse_sprite("red_damage_1-4"),
    damage_red_sprite.parse_sprite("red_damage_1-5"),
    damage_red_sprite.parse_sprite("red_damage_1-6"),
    damage_red_sprite.parse_sprite("red_damage_1-7")
]
anim_red_damage = {"name":"red_damage", 
                   "effect_list":damage_red_sprite_effect,
                   "animation_speed":0.3,
                   "image_size":(32,32),
                   "image_count":len(damage_red_sprite_effect)}
all_animations.append(anim_red_damage)

#BOULDER
animated_boulder = Spritesheet("spritesheets\\animated_boulder.png")
animated_boulder_effect = [
    animated_boulder.parse_sprite("animated_boulder-0"),
    animated_boulder.parse_sprite("animated_boulder-1"),
    animated_boulder.parse_sprite("animated_boulder-2"),
    animated_boulder.parse_sprite("animated_boulder-3"),
    animated_boulder.parse_sprite("animated_boulder-4"),
    animated_boulder.parse_sprite("animated_boulder-5"),
    animated_boulder.parse_sprite("animated_boulder-6"),
    animated_boulder.parse_sprite("animated_boulder-7"),
    animated_boulder.parse_sprite("animated_boulder-8"),
    animated_boulder.parse_sprite("animated_boulder-9"),
    animated_boulder.parse_sprite("animated_boulder-10"),
    animated_boulder.parse_sprite("animated_boulder-11"),
]
animated_boulder = {"name":"boulder",
                   "effect_list":animated_boulder_effect,
                   "animation_speed":0.1,
                   "image_size":(32,32),
                   "image_count":len(animated_boulder_effect)}
all_animations.append(animated_boulder)












if __name__ == "__main__":
    animasyon_listesi = list(animation["name"] for animation in all_animations)
    print(f"Ulaşabileceğiniz Animasyonlar: {animasyon_listesi}")
