from settings import *

class CollisionSprite(pygame.sprite.Sprite):
    def __init__(self, pos: tuple[float, float], size: tuple[float, float], groups: tuple[pygame.sprite.Group, ...]):
        super().__init__(groups)
        self.image: pygame.Surface = pygame.Surface(size)
        self.image.fill("blue")
        self.rect: pygame.FRect = self.image.get_frect(center = pos)
