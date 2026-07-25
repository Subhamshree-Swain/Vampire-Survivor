from settings import *
from sprites import CollisionSprite
from groups import AllSprites
from player import Player

class Enemy(pygame.sprite.Sprite):
    def __init__(self, frames: list[pygame.Surface], pos: tuple[float, float], player: Player, groups: tuple[pygame.sprite.Group, ...], collision_sprites: pygame.sprite.Group):
        super().__init__(groups)
        self.frames = frames
        self.image: pygame.Surface = self.frames[0]
        self.rect: pygame.FRect = self.image.get_frect(center = pos)
        self.hitbox_rect: pygame.FRect = self.rect.inflate(-30, -40)
        self.collision_sprites: pygame.sprite.Group = collision_sprites
        self.frame_index: float = 0
        self.player: Player = player

        # movement
        self.speed: int = 250

        self.death_time: int = 0
        self.death_duration: int = 400 # ms


    def move(self, dt: float):
        player_pos: pygame.math.Vector2 = pygame.math.Vector2(self.player.rect.center)
        enemy_pos: pygame.math.Vector2 = pygame.math.Vector2(self.rect.center)
        self.direction: pygame.math.Vector2 = (player_pos - enemy_pos).normalize() if (player_pos - enemy_pos) else pygame.math.Vector2(0, 0)

        self.hitbox_rect.centerx += self.direction.x * self.speed * dt
        self.collision("horizontal")

        self.hitbox_rect.centery += self.direction.y * self.speed * dt
        self.collision("vertical")

        self.rect.center = self.hitbox_rect.center

    def collision(self, direction: str):
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox_rect):
                if direction == "horizontal":
                    if self.direction.x > 0: self.hitbox_rect.right = sprite.rect.left
                    if self.direction.x < 0: self.hitbox_rect.left = sprite.rect.right
                else:
                    if self.direction.y > 0: self.hitbox_rect.bottom = sprite.rect.top
                    if self.direction.y < 0: self.hitbox_rect.top = sprite.rect.bottom

    def animate(self, dt: float):
        self.frame_index += 5 * dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]

    def destroy(self):
        # timer
        self.death_time = pygame.time.get_ticks()
        # changing the image
        mask: pygame.mask.Mask = pygame.mask.from_surface(self.frames[0])
        surf: pygame.Surface = mask.to_surface(setcolor="white", unsetcolor="black")
        surf.set_colorkey("black")
        self.image = surf

    def death_timer(self):
        if pygame.time.get_ticks() - self.death_time >= self.death_duration:
            self.kill()

    def update(self, dt: float):
        if self.death_time == 0:
            self.move(dt)
            self.animate(dt)
        else:
            self.death_timer()
