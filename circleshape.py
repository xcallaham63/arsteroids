import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self: "CircleShape", *groups) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__(*groups)

        self.radius: float = 0
        self.position: pygame.Vector2 = pygame.Vector2(0, 0)
        self.velocity: pygame.Vector2 = pygame.Vector2(0, 0)
        self.image: pygame.Surface = pygame.Surface((0, 0))
        self.rect: pygame.Rect = self.image.get_rect()

    def set_attrs(self: "CircleShape", x: float, y: float, radius: float) -> None:
        self.radius = radius
        self.position.x=x
        self.position.y=y
        self.rect.width=int(self.radius*2)
        self.rect.height=int(self.radius*2)
        self.rect.center=(round(x),round(y))

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def collides_with(self, other: "CircleShape") -> bool:
        my_pos=pygame.Vector2(int(self.rect.center[0]),int(self.rect.center[1]))
        other_pos=pygame.Vector2(other.rect.center[0],other.rect.center[1])
        return my_pos.distance_to(other_pos)<=self.radius+other.radius

    def wraparound(self) -> pygame.Vector2:
        new_pos=self.position.copy()

        if self.position.x<0-self.radius:
            new_pos.x=SCREEN_WIDTH-self.radius
        if self.position.x>SCREEN_WIDTH+self.radius:
            new_pos.x=0+self.radius
        if self.position.y<0-self.radius:
            new_pos.y=SCREEN_HEIGHT-self.radius
        if self.position.y>SCREEN_HEIGHT+self.radius:
            new_pos.y=0+self.radius

        return new_pos

    def wrap_coords(self, radius) -> pygame.Vector2 | None:
        x=self.position.x
        y=self.position.y

        if x<radius:
            wrap_x=x+SCREEN_WIDTH
        elif x>SCREEN_WIDTH-radius:
            wrap_x=x-SCREEN_WIDTH
        else:
            wrap_x=x
        if y<radius:
            wrap_y=y+SCREEN_HEIGHT
        elif y>SCREEN_HEIGHT-radius:
            wrap_y=y-SCREEN_HEIGHT
        else:
            wrap_y=y

        return None if wrap_x==x and wrap_y==y else pygame.Vector2(wrap_x,wrap_y)
