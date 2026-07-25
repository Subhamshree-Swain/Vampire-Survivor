from settings import *
from player import Player
from math import atan2, degrees
from collections.abc import Sequence

class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos: tuple[float, float], surf: pygame.Surface, groups: tuple[pygame.sprite.Group, ...]):
        super().__init__(groups)
        self.image: pygame.Surface = surf
        self.rect: pygame.FRect = self.image.get_frect(topleft = pos)
        self.ground: bool = True

class CollisionSprite(pygame.sprite.Sprite):
    def __init__(self, pos: tuple[float, float], surf: pygame.Surface, groups: tuple[pygame.sprite.Group, ...]):
        super().__init__(groups)
        self.image: pygame.Surface = surf
        self.rect: pygame.FRect = self.image.get_frect(topleft = pos)

class Gun(pygame.sprite.Sprite):
    def __init__(self, player: Player, groups: Sequence[pygame.sprite.Group] | pygame.sprite.Group, bullet_group: pygame.sprite.Group):
        # player connection
        self.player: Player = player
        self.distance: int = 140
        self.player_direction: pygame.math.Vector2 = pygame.math.Vector2(0, 1)

        super().__init__(groups)
        self.gun_surf: pygame.Surface = pygame.image.load(join("images", "gun", "gun.png")).convert_alpha()
        self.image: pygame.Surface = self.gun_surf
        self.rect: pygame.FRect = self.image.get_frect(center = self.player.rect.center + self.player_direction * self.distance)

        # bullet specifics
        self.can_shoot: bool = True
        self.bullet_cooldown: int = 100 # ms
        self.bullet_group: pygame.sprite.Group = bullet_group
        self.shoot_sound: pygame.mixer.Sound = pygame.mixer.Sound(join("audio", "shoot.wav"))


    def get_direction(self):
        mouse_pos: pygame.math.Vector2 = pygame.math.Vector2(pygame.mouse.get_pos())
        player_pos: pygame.math.Vector2 = pygame.math.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)

        self.player_direction = (mouse_pos - player_pos).normalize() if (mouse_pos - player_pos) else self.player_direction

    def rotate_gun(self):
        angle: float = degrees(atan2(self.player_direction.x, self.player_direction.y)) - 90
        if self.player_direction.x > 0:
            self.image = pygame.transform.rotozoom(self.gun_surf, angle, 1)
        else:
            self.image = pygame.transform.rotozoom(self.gun_surf, abs(angle), 1)
            self.image = pygame.transform.flip(self.image, False, True)

    def update(self, *args):
        self.get_direction()
        self.rotate_gun()
        self.input()
        self.gun_cooldown()
        self.rect.center = self.player.rect.center + self.player_direction * self.distance

    def input(self):
        just_pressed_mouse_button: tuple = pygame.mouse.get_just_pressed()
        if just_pressed_mouse_button[0] and self.can_shoot:
            pos: pygame.math.Vector2 = self.rect.center + self.player_direction * 50
            Bullet(pos, self.player_direction, self.groups() + [self.bullet_group])
            self.shoot_sound.play()
            self.can_shoot = False
            self.bullet_shoot_time: int = pygame.time.get_ticks()

    def gun_cooldown(self):
        if not self.can_shoot:
            current_time: int = pygame.time.get_ticks()
            if current_time - self.bullet_shoot_time >= self.bullet_cooldown: self.can_shoot = True

class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos: tuple[float, float], direction: pygame.math.Vector2, groups: Sequence[pygame.sprite.Group] | pygame.sprite.Group):
        super().__init__(groups)
        self.image: pygame.Surface = pygame.image.load(join("images", "gun", "bullet.png")).convert_alpha()
        self.rect: pygame.FRect = self.image.get_frect(center = pos)

        self.direction: pygame.math.Vector2 = direction
        self.speed: int = 1200

        self.spawn_time: int = pygame.time.get_ticks()
        self.life_time: int = 1000 # ms

    def update(self, dt: float):
        self.rect.center += self.direction * self.speed * dt

        if pygame.time.get_ticks() - self.spawn_time > self.life_time: self.kill()
