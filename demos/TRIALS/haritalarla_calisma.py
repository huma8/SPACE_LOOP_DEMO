import pygame
import os

# Initialize Pygame
pygame.init()

# Set up the display
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Scrollable Map')






#HARITAYA RESİM EKLEMEK İSTERSEN.
#map_img = pygame.image.load(os.path.join('path', 'to', 'your', 'map.png')).convert()

#map_width = map_img.get_width()
#map_height = map_img.get_height()







# Create the map Surface
map_surf = pygame.Surface((1600, 1200), pygame.SRCALPHA)

# Define the camera dimensions
camera_width = 800
camera_height = 600

# Define the initial camera position
camera_x = 0
camera_y = 0

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Handle key presses
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                camera_x += 5
            if event.key == pygame.K_RIGHT:
                camera_x -= 5
            if event.key == pygame.K_UP:
                camera_y += 5
            if event.key == pygame.K_DOWN:
                camera_y -= 5

    # Clamp the camera position to the map boundaries
    camera_x = max(-(map_surf.get_width() - camera_width), min(0, camera_x))
    camera_y = max(-(map_surf.get_height() - camera_height), min(0, camera_y))

    # Draw the map
    screen.blit(map_surf, (0, 0), (camera_x, camera_y, camera_width, camera_height))

    # Add a tree image to the map
    tree_img = pygame.image.load(os.path.join('path', 'to', 'tree.png')).convert_alpha()
    map_surf.blit(tree_img, (500, 500))

    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()