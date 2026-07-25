from settings import *
from player import Player
from sprites import *
from pytmx import TiledMap
from pytmx.util_pygame import load_pygame
from groups import AllSprites

import random

class Game:
    def __init__(self):
        pygame.init()
        self.display_surface: pygame.Surface = pygame.display.set_mode(size=(WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Vampire-Survivor")
        self.clock: pygame.time.Clock = pygame.time.Clock()
        self.running: bool = True

        # groups
        self.all_sprites: AllSprites = AllSprites()
        self.collision_sprites: pygame.sprite.Group = pygame.sprite.Group()
        self.bullet_sprites: pygame.sprite.Group = pygame.sprite.Group()

        self.setup()

    def setup(self):
        map: TiledMap = load_pygame(join("data", "maps", "world.tmx"))
        for x, y, image in map.get_layer_by_name("Ground").tiles():
            Sprite((x * TILE_SIZE, y * TILE_SIZE), image, (self.all_sprites,))

        for obj in map.get_layer_by_name("Collisions"):
            CollisionSprite((obj.x, obj.y), pygame.Surface(size=(obj.width, obj.height)), (self.collision_sprites,))


        for obj in map.get_layer_by_name("Objects"):
            CollisionSprite((obj.x, obj.y), obj.image, (self.all_sprites, self.collision_sprites))

        for obj in map.get_layer_by_name("Entities"):
            if obj.name == "Player":
                self.player: Player = Player((obj.x, obj.y), self.all_sprites, self.collision_sprites)


        self.gun: Gun = Gun(self.player, (self.all_sprites,), self.bullet_sprites)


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
            self.all_sprites.draw(self.player.rect.center)
            pygame.display.update()

        pygame.quit()

if __name__ == "__main__":
    game: Game = Game()
    game.run()
