import pygame
class UI:
    def __init__(self):
        # Font setup
        self.font = pygame.font.SysFont("arial", 24)
        self.big_font = pygame.font.SysFont("arial", 48)

        # Colors
        self.white = (255, 255, 255)
        self.red = (200, 50, 50)

    def draw(self, screen, score, goats_left, game_over):
        """Draw score, goats remaining, and game over message"""

        # Score text
        score_text = self.font.render(f"Score: {score}", True, self.white)
        screen.blit(score_text, (10, 10))

        # Goats remaining text
        goats_text = self.font.render(f"Goats Left: {goats_left}", True, self.white)
        screen.blit(goats_text, (10, 40))

        # Game over message
        if game_over:
            game_over_text = self.big_font.render("GAME OVER", True, self.red)
            rect = game_over_text.get_rect(center=(screen.get_width() // 2,screen.get_height() // 2)) 
            screen.blit(game_over_text, rect)
            restart_text = self.font.render("Press R to Restart", True, self.white)
            restart_rect = restart_text.get_rect(center=(screen.get_width() // 2,screen.get_height() // 2 + 60))
            screen.blit(restart_text, restart_rect)

