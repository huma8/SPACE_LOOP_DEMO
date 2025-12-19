"""

#init
self.gemi = Vehicle_With_Guns()
#vehicleın içinde mask olması lazım:
self.mask = pygame.mask.from_surface(self.image)



self.test = pygame.image.load(r"images\spaceships\AssaultboatB.png").convert_alpha()
self.test_rect = self.test.get_rect()
self.test_mask = pygame.mask.from_surface(self.test)
self.mask_of_test = self.test_mask.to_surface()     #maskeyi gösterir.



#draw
self.canvas.blit(self.mask_of_test,(50,50))



#update
if self.test_mask.overlap(self.gemi.mask, offset=(self.gemi.rect.x - self.test_rect.x, self.gemi.rect.y - self.test_rect.y)):
    print("çarptım")


"""







