"""
class Crosshair(pygame.sprite.Sprite):
    def __init__(self, groups=UI_group, type="basic"):
        super().__init__(groups)
        #mouse crosshair.
        pygame.mouse.set_visible(False)
        self.image = pygame.image.load(r"images\UI\Crosshair\\target_22.png")
        self.rect = self.image.get_rect()
        #pygame.transform.scale(self.image, (50,50), groups.draw()[1])

    def update(self, mouse_pos:tuple):
        self.rect.center = mouse_pos
"""