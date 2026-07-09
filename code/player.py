from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, group: pygame.sprite.Group):
        super().__init__(group)
        self.image: pygame.Surface = pygame.image.load(join("images", "player", "down", "0.png")).convert_alpha()
        self.rect: pygame.FRect = self.image.get_frect(center = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2))
        self.direction: pygame.math.Vector2 = pygame.math.Vector2(0, 0)
        self.speed: int = 300

    def input(self):
        keys: pygame.key.ScancodeWrapper = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT] | keys[pygame.K_d]) - int(keys[pygame.K_LEFT] | keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_DOWN] | keys[pygame.K_s]) - int(keys[pygame.K_UP] | keys[pygame.K_w])

    def move(self, dt: float):
        self.direction = self.direction.normalize() if self.direction else self.direction
        self.rect.center += self.direction * self.speed * dt

    def update(self, dt: float):
        self.input()
        self.move(dt)
