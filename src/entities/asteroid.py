import pygame
import random
import math


class Asteroid:
    def __init__(self):
        self.x = random.randint(0, 800)
        self.y = random.randint(0, 600)
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)
        self.radius = random.randint(20, 50)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        # Wrap around screen edges
        if self.x < -self.radius:
            self.x = 800 + self.radius
        elif self.x > 800 + self.radius:
            self.x = -self.radius
        if self.y < -self.radius:
            self.y = 600 + self.radius
        elif self.y > 600 + self.radius:
            self.y = -self.radius

    def draw(self, screen):
        pygame.draw.circle(
            screen, (128, 128, 128), (int(self.x), int(self.y)), self.radius
        )
