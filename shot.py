from circleshape import CircleShape
from constants import SHOT_RADIUS
import pygame

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, radius=SHOT_RADIUS)

    def spawn(position, velocity):
        shot = Shot(position.x, position.y)
        shot.velocity = velocity 

    def update(self, dt):
        self.position += self.velocity* dt
    
    def draw(self, screen):
        pygame.draw.circle(screen, "red", width=2, center=self.position, radius=self.radius)