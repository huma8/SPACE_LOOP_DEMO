import pygame
from groups import UI_group

class Material:
    def __init__(self, name, color, value=1):
        self.name = name
        self.color = color
        self.value = value

# Define material types
MATERIALS = {
    "iron": Material("Iron", (169, 169, 169), 1),
    "copper": Material("Copper", (184, 115, 51), 2),
    "gold": Material("Gold", (255, 215, 0), 5),
    "crystal": Material("Crystal", (147, 112, 219), 10)
}

class Inventory:
    def __init__(self):
        self.materials = {name: 0 for name in MATERIALS.keys()}
    
    def add_material(self, material_name, amount=1):
        if material_name in self.materials:
            self.materials[material_name] += amount
    
    def get_total_value(self):
        return sum(self.materials[name] * MATERIALS[name].value 
                  for name in self.materials)

class InventoryUI(pygame.sprite.Sprite):
    def __init__(self, inventory):
        super().__init__()
        self.inventory = inventory
        self.font = pygame.font.Font(None, 24)
        self.visible = False  # Start hidden
        self.update_display()
    
    def toggle_visibility(self):
        self.visible = not self.visible
        self.update_display()
    
    def update_display(self):
        if not self.visible:
            self.image = pygame.Surface((0, 0))  # Empty surface when hidden
            self.rect = pygame.Rect(0, 0, 0, 0)
            return
            
        # Create inventory panel
        panel_width = 200
        panel_height = 300
        self.image = pygame.Surface((panel_width, panel_height))
        self.image.fill((50, 50, 50))
        pygame.draw.rect(self.image, (100, 100, 100), self.image.get_rect(), 2)
        
        # Title
        title = self.font.render("INVENTORY", True, (255, 255, 255))
        self.image.blit(title, (10, 10))
        
        # Materials
        y_offset = 40
        for name, amount in self.inventory.materials.items():
            material = MATERIALS[name]
            color = material.color
            text = f"{name.capitalize()}: {amount}"
            rendered = self.font.render(text, True, color)
            self.image.blit(rendered, (10, y_offset))
            y_offset += 25
        
        # Total value
        total_text = f"Total Value: {self.inventory.get_total_value()}"
        total_rendered = self.font.render(total_text, True, (255, 255, 0))
        self.image.blit(total_rendered, (10, y_offset + 20))
        
        self.rect = self.image.get_rect()
        # Position will be set in draw method
