import pygame
import random
from player import Player
from goat import Goat
from infection_manager import InfectionManager
from ui import UI


class Game:
    def __init__(self, screen, width, height, explosion_sound=None, capture_sound=None, difficulty="Medium"):
        self.screen = screen
        self.width = width
        self.height = height
        self.explosion_sound = explosion_sound
        self.capture_sound = capture_sound

        self.ui = UI()
        self.player = Player(width // 2, height // 2)
        self.infection_manager = InfectionManager()

        # Difficulty settings
        self.set_difficulty(difficulty)

        # Background
        try:
            self.background = pygame.image.load("penbackground.png")
            self.background = pygame.transform.scale(self.background, (width, height))
        except:
            self.background = pygame.Surface((width, height))
            self.background.fill((50, 150, 50))

        self.reset()

    def set_difficulty(self, difficulty):
        """Set starting number of goats and infection speed based on difficulty"""
        self.difficulty = difficulty
        if difficulty == "Easy":
            self.starting_goats = 4
            self.infection_manager.infection_radius = 25
            self.infection_speed = 1  # slower infection
        elif difficulty == "Medium":
            self.starting_goats = 6
            self.infection_manager.infection_radius = 35
            self.infection_speed = 2
        elif difficulty == "Hard":
            self.starting_goats = 10
            self.infection_manager.infection_radius = 50
            self.infection_speed = 3
        else:
            self.starting_goats = 6
            self.infection_manager.infection_radius = 35
            self.infection_speed = 2


    def create_goats(self):
        """Create initial goat list and infect one at random"""
        self.goats = []
        for _ in range(13):
            x = random.randint(50, self.width - 50)
            y = random.randint(50, self.height - 50)
            self.goats.append(Goat(x, y))

        # Infect one randomly
        random.choice(self.goats).infect()

    def reset(self):
        """Reset game state for restart"""
        self.score = 0
        self.game_over = False
        self.player.rect.center = (self.width // 2, self.height // 2)
        self.create_goats()

    def update(self):
        if self.game_over:
            return

        keys = pygame.key.get_pressed()
        self.player.update(keys, self.width, self.height)

        # Update goats
        for goat in self.goats:
            goat.update(self.width, self.height)

        # Spread infection
        self.infection_manager.spread_infection(self.goats)

        # Check explosions
        exploded_goats = self.infection_manager.check_explosions(self.goats)
        for goat in exploded_goats:
            self.goats.remove(goat)
            self.score -= 5
            if self.explosion_sound:
                self.explosion_sound.play()

        # Check collisions with Bosco
        for goat in self.goats[:]:
            if self.player.rect.colliderect(goat.rect):
                self.goats.remove(goat)
                self.score += 10
                if self.capture_sound:
                    self.capture_sound.play()

        # Win / Lose conditions
        if len(self.goats) == 0 or self.score < -20:
            self.game_over = True

    def draw(self):
        # Draw background
        self.screen.blit(self.background, (0, 0))

        # Draw player
        self.player.draw(self.screen)

        # Draw goats
        for goat in self.goats:
            goat.draw(self.screen)

        # Draw UI
        self.ui.draw(self.screen, self.score, len(self.goats), self.game_over)
