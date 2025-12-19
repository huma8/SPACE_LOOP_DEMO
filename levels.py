import pygame
import sys

from settings import MAP_SIZES, COLORS, SCREEN_WIDTH, SCREEN_HEIGHT, FPS, GAME_MODE, LANGUAGE
from groups import All_Groups
from objects import Asteroid, Mine
from characters import Player
from camera import Camera
from materials import Inventory, InventoryUI




class Level():
    def __init__(self) -> None:
        #GENERAL
        self.map = pygame.Surface(MAP_SIZES)
        self.camera = Camera()
        self.groups = All_Groups()

        # Inventory system
        self.inventory = Inventory()
        self.inventory_ui = InventoryUI(self.inventory)
        self._last_keys = pygame.key.get_pressed()  # Initialize for key press detection

        #LEVEL LAYOUT
        self.player = Player()
        for i in range(100):
            Mine()
            Asteroid()

    def check_collisions(self):
        # Check projectile-meteor collisions
        for projectile in self.groups.projectile_group:
            hit_meteors = pygame.sprite.spritecollide(projectile, self.groups.meteoral_group, False, pygame.sprite.collide_mask)
            for meteor in hit_meteors:
                projectile.kill()
                material_drop = meteor.take_damage()
                if material_drop:
                    material_type, amount = material_drop
                    self.inventory.add_material(material_type, amount)
                    self.inventory_ui.update_display()

    def draw(self, display_surface):
        self.map.fill(COLORS["blue"])
        
        camera_rect = pygame.Rect(self.camera.x, self.camera.y, SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Draw world objects (affected by camera)
        for group in [self.groups.meteoral_group, self.groups.vehicle_group, 
                      self.groups.projectile_group, self.groups.character_group,
                      self.groups.player_group, self.groups.weapon_group,
                      self.groups.effects_group]:
            for sprite in group:
                if hasattr(sprite, 'rect') and camera_rect.colliderect(sprite.rect):
                    self.map.blit(sprite.image, sprite.rect)
        
        # Blit the world to screen
        display_surface.blit(self.map, (-self.camera.x, -self.camera.y))
        
        # Draw UI elements directly to screen (not affected by camera)
        if self.inventory_ui.visible:
            self.inventory_ui.rect.topright = (SCREEN_WIDTH - 10, 10)
            display_surface.blit(self.inventory_ui.image, self.inventory_ui.rect)

    def update(self):
        self.groups.update()
        self.check_collisions()
        self.camera.update(self.player)

    def handle_events(self, keys, mouse_pos, mouse_button):
        aligned_mouse_pos = self.camera.mouse_pos(mouse_pos)
        self.player.custom_update(keys, aligned_mouse_pos, mouse_button)
        
        # Handle inventory toggle (check for key press, not hold)
        if hasattr(self, '_last_keys'):
            if keys[pygame.K_i] and not self._last_keys[pygame.K_i]:
                self.inventory_ui.toggle_visibility()
        self._last_keys = keys


