from circleshape import CircleShape
import pygame
from constants import ASTEROID_MIN_RADIUS
import random


class Asteroid(CircleShape):
   
    def __init__(self,x,y,radius):
        super().__init__(x=x,y=y,radius=radius)
        
    def update(self, dt):
        self.position += self.velocity * dt
    
    def draw(self, screen):
        pygame.draw.circle(screen, "cyan", width=2, center=self.position, radius=self.radius)

    def split(self):
        print("in split")
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            angle = random.uniform(20,50)
            newRadius = self.radius - ASTEROID_MIN_RADIUS
            asteroidA = Asteroid(self.position.x,self.position.y,newRadius)
            asteroidA.velocity = self.velocity.rotate(angle)*1.2
            asteroidB = Asteroid(self.position.x, self.position.y,newRadius)
            asteroidB.velocity = self.velocity.rotate(-angle)*1.2
            
            