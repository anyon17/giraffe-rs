import pygame
import math


class Ship:
    def __init__(self):
        self.x = 400
        self.y = 300
        self.angle = 0
        self.vx = 0
        self.vy = 0
        self.radius = 10

    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.angle -= 5
        if keys[pygame.K_RIGHT]:
            self.angle += 5
        if keys[pygame.K_UP]:
            self.vx += math.cos(math.radians(self.angle)) * 0.1
            self.vy += math.sin(math.radians(self.angle)) * 0.1

    def update(self):
        self.x += self.vx
        self.y += self.vy
        # Wrap around screen edges
        if self.x < 0:
            self.x = 800
        elif self.x > 800:
            self.x = 0
        if self.y < 0:
            self.y = 600
        elif self.y > 600:
            self.y = 0

    def draw(self, screen):
        # Draw ship as a simple triangle
        points = [
            (
                self.x + math.cos(math.radians(self.angle)) * 15,
                self.y + math.sin(math.radians(self.angle)) * 15,
            ),
            (
                self.x + math.cos(math.radians(self.angle + 135)) * 10,
                self.y + math.sin(math.radians(self.angle + 135)) * 10,
            ),
            (
                self.x + math.cos(math.radians(self.angle - 135)) * 10,
                self.y + math.sin(math.radians(self.angle - 135)) * 10,
            ),
        ]
        pygame.draw.polygon(screen, (255, 255, 255), points)

    def collides_with(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        dist = math.sqrt(dx**2 + dy**2)
        return dist < self.radius + other.radius
