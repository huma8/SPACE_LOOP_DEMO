import pygame
from settings import COLORS

# Global sprite groups for backward compatibility
all_sprites = pygame.sprite.Group()
player_group = pygame.sprite.GroupSingle()
character_group = pygame.sprite.Group()
containers_group = pygame.sprite.Group()
meteoral_group = pygame.sprite.Group()
UI_group = pygame.sprite.Group()
vehicle_group = pygame.sprite.Group()
weapon_group = pygame.sprite.Group()
projectile_group = pygame.sprite.Group()
effects_group = pygame.sprite.Group()

class All_Groups():
    def __init__(self) -> None:
        self.all_sprites = all_sprites
        self.player_group = player_group
        self.character_group = character_group
        self.containers_group = containers_group
        self.meteoral_group = meteoral_group
        self.UI_group = UI_group
        self.vehicle_group = vehicle_group
        self.weapon_group = weapon_group
        self.projectile_group = projectile_group
        self.effects_group = effects_group
        self.dirty_rects = []

    def update(self):
        for group in [self.meteoral_group, self.vehicle_group, self.projectile_group,
                      self.character_group, self.player_group, self.weapon_group,
                      self.effects_group, self.UI_group]:
            group.update()

    def draw(self, map):
        # Clear dirty rectangles
        for rect in self.dirty_rects:
            map.fill(COLORS["blue"], rect)
        
        self.dirty_rects.clear()
        
        # Draw and track dirty rectangles
        for group in [self.meteoral_group, self.vehicle_group, self.projectile_group,
                      self.character_group, self.player_group, self.weapon_group,
                      self.effects_group, self.UI_group]:
            for sprite in group:
                self.dirty_rects.append(sprite.rect)
            group.draw(map)
