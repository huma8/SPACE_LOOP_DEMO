import pygame
import math



def angle_to_target(source, target):
    angle = math.atan2(target[1] - source.centery, target[0] - source.centerx)
    angle = math.degrees(angle)
    current_rotation = -angle
    return current_rotation



def rotate_with_parent(pos, distance, pivot, rotation_angle):
    """@command internetten nasıl yazılır öğren."""
    direction = pygame.math.Vector2(pivot - pos).normalize()
    new_pos = pivot + distance * direction.rotate(-rotation_angle)
    return new_pos, direction

