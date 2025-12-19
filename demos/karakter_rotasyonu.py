
#karakterin yavaş yavaş dönmesini sağlamak

self.current_rotation = 0
self.rotation_speed = 2  # Dönme hızını ayarla
self.max_rotation = 360  # Maksimum dönme açısını ayarla
def view(self):


        self.mouse_pos = pygame.mouse.get_pos()

        angle = math.atan2(self.mouse_pos[1] - self.rect.centery, self.mouse_pos[0] - self.rect.centerx)
        angle = math.degrees(angle)

        # Mevcut dönme miktarını hedef dönme miktarına doğru yavaşça güncelle
        target_rotation = -angle

        # Karakterin dönme yönünü belirle
        if target_rotation < 0:
            target_rotation += 360

        if self.current_rotation < 0:
            self.current_rotation += 360

        # Hedef dönme açısına doğru yavaşça dön
        if self.current_rotation != target_rotation:
            # Dönme yönünü belirle
            direction = 1 if (target_rotation - self.current_rotation) > 0 else -1

            # Dönme miktarını güncelle
            self.current_rotation += direction * min(self.rotation_speed, abs(target_rotation - self.current_rotation))

        # Mevcut dönme miktarını sınırla
        if self.current_rotation > self.max_rotation:
            self.current_rotation = self.max_rotation
        elif self.current_rotation < -self.max_rotation:
            self.current_rotation = -self.max_rotation

        # Karakteri döndür
        self.image = pygame.transform.rotate(self.original_image, self.current_rotation)
        self.rect = self.image.get_rect(center=self.rect.center)