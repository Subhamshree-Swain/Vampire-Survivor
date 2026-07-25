from settings import *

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
