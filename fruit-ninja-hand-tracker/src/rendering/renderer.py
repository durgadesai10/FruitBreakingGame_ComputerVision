import pygame

def draw_circle(screen, position, radius, color):
    pygame.draw.circle(screen, color, position, radius)

def update_display(screen):
    pygame.display.flip()