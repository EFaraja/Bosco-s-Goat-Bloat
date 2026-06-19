import pygame
import random


class Goat:
    def __init__(self, x, y):
        # Load images
        self.normal_image = pygame.image.load("goat.png")
        self.infected_image = pygame.image.load("infectedgoat.png")

        self.normal_image = pygame.transform.scale(self.normal_image, (75, 75))
        self.infected_image = pygame.transform.scale(self.infected_image, (75, 75))

        self.image = self.normal_image

        # Position
        self.rect = self.image.get_rect(center=(x, y))

        # Movement
        self.speed = random.randint(1, 3)
        self.direction = pygame.Vector2(random.choice([-1, 1]), random.choice([-1, 1]))

        # Infection state
        self.infected = False
        self.infection_timer = 0
        self.max_infection_time = 300  # frames (~5 seconds at 60 FPS)

    def infect(self):
        """Turn this goat into an infected goat"""
        if not self.infected:
            self.infected = True
            self.image = self.infected_image
            self.infection_timer = 0

    def update(self, screen_width, screen_height):
        """Update goat movement and infection timer"""

        # Random movement
        self.rect.x += self.direction.x * self.speed
        self.rect.y += self.direction.y * self.speed

        # Bounce off walls
        if self.rect.left <= 0 or self.rect.right >= screen_width:
            self.direction.x *= -1
        if self.rect.top <= 0 or self.rect.bottom >= screen_height:
            self.direction.y *= -1

        # Random direction change
        if random.randint(0, 100) < 2:
            self.direction = pygame.Vector2(
                random.choice([-1, 0, 1]),
                random.choice([-1, 0, 1])
            )

        # Infection countdown
        if self.infected:
            self.infection_timer += 1

    def is_ready_to_explode(self):
        """Check if goat should explode"""
        return self.infected and self.infection_timer >= self.max_infection_time

    def draw(self, screen):
        """Draw goat on the screen"""
        screen.blit(self.image, self.rect)
