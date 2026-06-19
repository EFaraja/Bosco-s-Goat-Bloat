import pygame


class InfectionManager:
    def __init__(self):
        # Distance within which infection spreads
        self.infection_radius = 35

    def spread_infection(self, goats):
        """
        If an infected goat is close to a healthy goat,
        the healthy goat becomes infected.
        """
        for goat in goats:
            if not goat.infected:
                continue

            for other_goat in goats:
                if other_goat.infected:
                    continue

                distance = pygame.math.Vector2(
                    goat.rect.center
                ).distance_to(other_goat.rect.center)

                if distance < self.infection_radius:
                    other_goat.infect()

    def check_explosions(self, goats):
        """
        Check which goats have reached explosion time.
        Returns a list of goats that exploded.
        """
        exploded = []

        for goat in goats:
            if goat.is_ready_to_explode():
                exploded.append(goat)

        return exploded
