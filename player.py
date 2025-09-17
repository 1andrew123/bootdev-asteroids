from circleshape import CircleShape
from constants import PLAYER_RADIUS,PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOT_SPEED, PLAYER_SHOT_COOLDOWN
import pygame
from shot import Shot


class Player(CircleShape):
    def __init__(self, x,y):
        super().__init__(x,y,radius=PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = PLAYER_SHOT_COOLDOWN

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen,"white",self.triangle(), width=2)

    def rotate(self, dt):
        self.rotation += dt*PLAYER_TURN_SPEED

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.cooldown += dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot(dt)

    def move(self,dt):
        self.position += pygame.Vector2(0,1).rotate(self.rotation) *PLAYER_SPEED*dt

    def shoot(self, dt):
        if self.cooldown >= PLAYER_SHOT_COOLDOWN:
            vect = pygame.Vector2(0,1).rotate(self.rotation)
            Shot.spawn(position= self.position,velocity= vect*PLAYER_SHOT_SPEED)
            self.cooldown = 0
        
