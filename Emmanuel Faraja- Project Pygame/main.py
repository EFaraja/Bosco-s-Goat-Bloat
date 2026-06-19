import pygame
import sys
from game import Game

def show_menu(screen, clock):
    import os  # (or better: move this to top of file)

    BASE_DIR = os.path.dirname(__file__)  # ✅ DEFINE IT HERE

    difficulty = "Medium"
    menu_running = True

    # ✅ Load image ONCE (not inside loop)
    menu_bg = pygame.image.load(os.path.join(BASE_DIR, "introbackground.png"))
    menu_bg = pygame.transform.scale(menu_bg, (800, 600))

    while menu_running:
        screen.blit(menu_bg, (0, 0))

        pygame.display.flip()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return


def main():
    pygame.init()
    pygame.mixer.init()
    WIDTH, HEIGHT = 800, 600
    SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bosco's Goat Bloat 🐐💥")
    clock = pygame.time.Clock()
    FPS = 60

    # Load sounds
    try:
        explosion_sound = pygame.mixer.Sound("explosion.mp3")
        capture_sound = pygame.mixer.Sound("capture.mp3")
        pygame.mixer.music.load("backgroundmusic.mp3")
        pygame.mixer.music.play(-1)
    except:
        explosion_sound = None
        capture_sound = None

    # Show menu first
    difficulty = show_menu(SCREEN, clock)

    # Create game with selected difficulty
    game = Game(SCREEN, WIDTH, HEIGHT, explosion_sound, capture_sound, difficulty)

    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game.game_over:
                    game.reset()

        game.update()
        game.draw()
        pygame.display.flip()

    pygame.quit()

    sys.exit()


if __name__ == "__main__":
    main()
