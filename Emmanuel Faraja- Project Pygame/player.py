import pygame


class Player:
    def __init__(self, x, y):
        # Load Bosco image
        self.image = pygame.image.load("bosco.png")
        self.image = pygame.transform.scale(self.image, (70, 70))

        # Position and rectangle
        self.rect = self.image.get_rect(center=(x, y))

        # Movement speed
        self.speed = 5

    def update(self, keys, screen_width, screen_height):
        """Handle player movement and keep Bosco inside the screen"""

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        # Keep player inside window boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

    def draw(self, screen):
        """Draw Bosco on the screen"""
        screen.blit(self.image, self.rect)
