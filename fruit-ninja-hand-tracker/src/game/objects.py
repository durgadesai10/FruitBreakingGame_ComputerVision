import pygame

class Fruit:
    def __init__(self, position, radius):
        self.position = position
        self.radius = radius
        self.is_broken = False

    def draw(self, surface):
        if not self.is_broken:
            pygame.draw.circle(surface, (255, 0, 0), self.position, self.radius)

    def break_fruit(self):
        self.is_broken = True