from settings import *
from player import Player
from enemy import Enemy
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
        self.enemy_sprites: pygame.sprite.Group = pygame.sprite.Group()

        # Enemy timer
        self.enemy_spawn_event: int = pygame.event.custom_type()
        pygame.time.set_timer(self.enemy_spawn_event, 300)
        self.enemy_spawn_pos: list[tuple[float, float]] = []
        self.setup()

        # Sound
        self.game_music: pygame.mixer.Sound = pygame.mixer.Sound(join("audio", "music.wav"))
        self.game_music.set_volume(0.3)
        self.game_music.play(loops = -1)

        self.impact_sound: pygame.mixer.Sound = pygame.mixer.Sound(join("audio", "impact.ogg"))


    def setup(self):
        self.map: TiledMap = load_pygame(join("data", "maps", "world.tmx"))
        for x, y, image in self.map.get_layer_by_name("Ground").tiles():
            Sprite((x * TILE_SIZE, y * TILE_SIZE), image, (self.all_sprites,))

        for obj in self.map.get_layer_by_name("Collisions"):
            CollisionSprite((obj.x, obj.y), pygame.Surface(size=(obj.width, obj.height)), (self.collision_sprites,))


        for obj in self.map.get_layer_by_name("Objects"):
            CollisionSprite((obj.x, obj.y), obj.image, (self.all_sprites, self.collision_sprites))

        for obj in self.map.get_layer_by_name("Entities"):
            if obj.name == "Player":
                self.player: Player = Player((obj.x, obj.y), self.all_sprites, self.collision_sprites)
            else:
                self.enemy_spawn_pos.append((obj.x, obj.y))


        self.gun: Gun = Gun(self.player, (self.all_sprites,), self.bullet_sprites)

        self.enemy_surfaces: dict[str, list[pygame.Surface]] = {}
        enemy_type_list: list[str] = list(walk(join("images", "enemies")))[0][1]
        for enemy_type in enemy_type_list:
            self.enemy_surfaces[enemy_type] = []
            for dir, _, filenames in walk(join("images", "enemies", enemy_type)):
                for file in sorted(filenames, key = lambda name: int(name.split('.')[0])):
                    full_file_path: str = join(dir, file)
                    surf: pygame.Surface = pygame.image.load(full_file_path).convert_alpha()
                    self.enemy_surfaces[enemy_type].append(surf)

    def spawn_enemy(self):
        Enemy(self.enemy_surfaces[random.choice(list(self.enemy_surfaces.keys()))], random.choice(self.enemy_spawn_pos), self.player, (self.all_sprites, self.enemy_sprites), self.collision_sprites)

    def bullet_enemy_hit(self):
        if self.bullet_sprites:
            for bullet in self.bullet_sprites:
                collide_enemy: list[Enemy] = pygame.sprite.spritecollide(bullet, self.enemy_sprites, False, pygame.sprite.collide_mask)
                if collide_enemy:
                    for sprite in collide_enemy:
                        sprite.destroy()
                        self.impact_sound.play()
                    bullet.kill()

    def player_collision(self):
        if pygame.sprite.spritecollide(self.player, self.enemy_sprites, False, pygame.sprite.collide_mask):
            self.running = False

    def run(self):
        while self.running:
            dt: float = self.clock.tick() / 1000

            # event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == self.enemy_spawn_event:
                    self.spawn_enemy()

            # update
            self.all_sprites.update(dt)

            self.bullet_enemy_hit()
            self.player_collision()

            # draw
            self.display_surface.fill("black")
            self.all_sprites.draw(self.player.rect.center)
            pygame.display.update()

        pygame.quit()

if __name__ == "__main__":
    game: Game = Game()
    game.run()
