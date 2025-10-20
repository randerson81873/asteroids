import pygame
from constants import *
from player import *
from circleshape import *




def main():
    pygame.init()
    time_clock = pygame.time.Clock()
    dt = 0
    player_1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    cont = True
    while cont == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = time_clock.tick(60)/1000
        screen.fill("black")
        player_1.update(dt)
        player_1.draw(screen)
        pygame.display.flip()
        

    
    pygame.display.flip()
    

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
