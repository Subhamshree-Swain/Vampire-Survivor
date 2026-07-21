from settings import *
from player import Player

class Game:
    def __init__(self):
        pygame.init()
        self.display_surface: pygame.Surface = pygame.display.set_mode(size=(WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Vampire-Survivor")
        self.clock: pygame.time.Clock = pygame.time.Clock()
        self.running: bool = True

        # groups
        self.all_sprites: pygame.sprite.Group = pygame.sprite.Group()

        # sprites
        self.player: Player = Player(self.all_sprites)

    def run(self):
        while self.running:
            dt: float = self.clock.tick() / 1000

            # event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # update
            self.all_sprites.update(dt)

            # draw
            self.display_surface.fill("black")
            self.all_sprites.draw(self.display_surface)
            pygame.display.update()

        pygame.quit()

if __name__ == "__main__":
    game: Game = Game()
    game.run()
