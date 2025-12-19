import pygame
import sys
from particles import Particle, ExplodingParticle
from random import choice, randint, uniform #str, int, float

SCREEN_SIZES = SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600

pygame.init()
# SETUP
display_surface = pygame.display.set_mode((SCREEN_SIZES[0], SCREEN_SIZES[1]))
pygame.display.set_caption("SPACE LOOP")
clock = pygame.time.Clock()

particle_group = pygame.sprite.Group()
floating_particle_timer = pygame.event.custom_type()
pygame.time.set_timer(floating_particle_timer, 10)





def spawn_particles(number:int):
    for i in range(number):
        pos = pygame.mouse.get_pos()
        color = choice(["red", "blue", "purple", "orange", "yellow", "brown", "green", "gray", "cyan"])
        direction = pygame.math.Vector2(uniform(-1,1), uniform(-1,1))
        direction.normalize()   #bir dairenin her yarıçap uzunluğu eşittir.
        speed = randint(50, 400)

        Particle(groups=particle_group, pos=pos, color=color, direction=direction, speed=speed)


def spawn_exploding_particles(number:int):
    for i in range(number):
        pos = pygame.mouse.get_pos()
        color = choice(["red", "orange", "yellow", "brown"])
        direction = pygame.math.Vector2(uniform(-0.1,0.1), uniform(-0.1,0.1))
        direction.normalize()   #bir dairenin her yarıçap uzunluğu eşittir.
        speed = randint(300, 600)

        ExplodingParticle(groups=particle_group, pos=pos, color=color, direction=direction, speed=speed)


def spawn_floating_particles():
    init_pos = pygame.mouse.get_pos()
    pos = init_pos[0] + randint(-10,10), init_pos[1] + randint(-10,10)
    color = "red"
    direction = pygame.math.Vector2(0, -1)  #sadece yukarı çıksın deyü
    speed = randint(50, 400)

    Particle(groups=particle_group, pos=pos, color=color, direction=direction, speed=speed)


# MAIN LOOP
def main_loop():
    while True:
        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEMOTION:
                spawn_particles(10)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pressed()[0]:
                    spawn_exploding_particles(10)

            if event.type == floating_particle_timer:
                spawn_floating_particles()


        # CLOCK
        dt = clock.tick() / 1000
        

        # DRAW
        display_surface.fill([0, 0, 0])
        particle_group.update(dt)
        particle_group.draw(display_surface)
        
        
        
        
        # UPDATE
        pygame.display.update()     #or flip()


if __name__ == "__main__":
    main_loop()