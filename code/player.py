from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, group: pygame.sprite.Group, collision_sprites: pygame.sprite.Group):
        super().__init__(group)
        self.image: pygame.Surface = pygame.image.load(join("images", "player", "down", "0.png")).convert_alpha()
        self.rect: pygame.FRect = self.image.get_frect(center = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2))
        self.hitbox_rect: pygame.FRect = self.rect.inflate(-60, 0)

        # movement
        self.direction: pygame.math.Vector2 = pygame.math.Vector2(0, 0)
        self.speed: int = 300

        # collision
        self.collision_sprites: pygame.sprite.Group = collision_sprites

    def input(self):
        keys: pygame.key.ScancodeWrapper = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT] | keys[pygame.K_d]) - int(keys[pygame.K_LEFT] | keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_DOWN] | keys[pygame.K_s]) - int(keys[pygame.K_UP] | keys[pygame.K_w])

    def move(self, dt: float):
        self.direction = self.direction.normalize() if self.direction else self.direction

        self.hitbox_rect.x += self.direction.x * self.speed * dt
        self.collision('horizontal')

        self.hitbox_rect.y += self.direction.y * self.speed * dt
        self.collision('vertical')
        self.rect.center = self.hitbox_rect.center

    def collision(self, direction: str):
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox_rect):
                if direction == "horizontal":
                    if self.direction.x > 0: self.hitbox_rect.right = sprite.rect.left
                    if self.direction.x < 0: self.hitbox_rect.left = sprite.rect.right
                else:
                    if self.direction.y < 0: self.hitbox_rect.top = sprite.rect.bottom
                    if self.direction.y > 0: self.hitbox_rect.bottom = sprite.rect.top

    def update(self, dt: float):
        self.input()
        self.move(dt)
