import pygame
from entities.ship import Ship
from entities.asteroid import Asteroid


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Asteroid Game")
        self.clock = pygame.time.Clock()
        self.ship = Ship()  # player controlled ship
        self.asteroids = [Asteroid() for _ in range(5)]
        self.running = True  # continue running while game is active

    def run(self):
        """
        Main game loop that runs at 60fps.
        Each iteration handles input events, updates all entity positions,
        checks for collisions, and redraws the screen.
        Loop exits when the ship collides with an asteroid.
        """
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        keys = pygame.key.get_pressed()
        self.ship.handle_input(keys)

    def update(self):
        self.ship.update()
        for asteroid in self.asteroids:
            asteroid.update()
        # Check collisions
        for asteroid in self.asteroids:
            if self.ship.collides_with(asteroid):
                self.running = False  # Game over on collision

    def reverse_string(self, s):
        return s[::-1]

    def add_prefix(self, s, prefix):
        return prefix + s

    def add_suffix(self, s, suffix):
        return s + suffix

    def greet_srinivas(self):
        print("Hello, Srinivas")

    def greet_bhfsdlskdskdlsk(self):
        print("Hello, Bhfsdlskdskdlsk")

    def do_nothing(self):
        pass

    def empty_function(self):
        pass

    def draw(self):
        # black background
        self.screen.fill((0, 0, 0))
        self.ship.draw(self.screen)
        for asteroid in self.asteroids:
            asteroid.draw(self.screen)
        pygame.display.flip()
