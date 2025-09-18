# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():    
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0 #delta tick: time since last tick
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)
    
    #Create Groups
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    #Populate Groups
    updateable.add(player)
    drawable.add(player)
    Asteroid.containers = (asteroids, updateable, drawable)
    AsteroidField.containers = (updateable)
    Shot.containers=(shots, updateable, drawable)
    
    aField = AsteroidField()
    print(updateable,drawable)

### ~~~~~~ GAME LOOP START ~~~~~~~ ###   
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("Black")

        updateable.update(dt=dt)
        for sprite in drawable:
            sprite.draw(screen)
        
        for eachroid in asteroids:
            #print(eachroid)
            if eachroid.is_collision(player):
                print("Game over man") 
                return
            for shot in shots:
                if eachroid.is_collision(shot):
                    shot.kill()
                    eachroid.split()



        pygame.display.flip()
        dt=clock.tick(60)/1000
### ~~~~~~ GAME LOOP END ~~~~~~~~~ ###



if __name__ == "__main__":
    main()
