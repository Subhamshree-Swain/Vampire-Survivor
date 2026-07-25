from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos: tuple[float, float], group: pygame.sprite.Group, collision_sprites: pygame.sprite.Group):
        super().__init__(group)
        self.load_images()
        self.state, self.frame_index = "right", 0
        self.image: pygame.Surface = pygame.image.load(join("images", "player", "down", "0.png")).convert_alpha()
        self.rect: pygame.FRect = self.image.get_frect(center = pos)
        self.hitbox_rect: pygame.FRect = self.rect.inflate(-60, -90)

        # movement
        self.direction: pygame.math.Vector2 = pygame.math.Vector2(0, 0)
        self.speed: int = 500

        # collision
        self.collision_sprites: pygame.sprite.Group = collision_sprites

    def load_images(self):
        self.frames: dict[str, list[pygame.Surface]] = {"down": [], "left": [], "right": [], "up": []}

        for state in self.frames.keys():
            for dir, _, filenames in walk(join("images", "player", state)):
                for file in sorted(filenames, key=lambda name: int(name.split('.')[0])):
                    full_file_path: str = join(dir, file)
                    surf: pygame.Surface = pygame.image.load(full_file_path).convert_alpha()
                    self.frames[state].append(surf)

    def input(self):
        keys: pygame.key.ScancodeWrapper = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(keys[pygame.K_LEFT] or keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_DOWN] or keys[pygame.K_s]) - int(keys[pygame.K_UP] or keys[pygame.K_w])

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

    def animate(self, dt: float):
        # state
        if self.direction.x != 0:
            self.state = "right" if self.direction.x > 0 else "left"
        if self.direction.y != 0:
            self.state = "down" if self.direction.y > 0 else "up"


        # animation
        self.frame_index = self.frame_index + 5 * dt if self.direction else 0
        self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]

    def update(self, dt: float):
        self.input()
        self.move(dt)
        self.animate(dt)
