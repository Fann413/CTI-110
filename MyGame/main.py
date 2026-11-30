# Terminal --> New Terminal
# python -m pip install pygame-ce

import pygame
import os

# initialize pygame
pygame.init()

WIDTH, HEIGHT = 800, 600

# create the game screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Wow! this is a test!")

# load images
testplayer = pygame.image.load("player.jpg").convert_alpha()
testplayer = pygame.transform.scale(testplayer, (100,100))


background = pygame.image.load("background.jpg").convert_alpha()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# place player on screen
player_rect = testplayer.get_rect(center = (WIDTH // 2, HEIGHT // 2))

# main loop
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # allow user to control the lil guy
    keys = pygame.key.get_pressed()
    
    # Update player position
    if keys[pygame.K_LEFT]:
        player_rect.x -= 5
    if keys[pygame.K_RIGHT]:
        player_rect.x += 5
    if keys[pygame.K_UP]:
        player_rect.y -= 5
    if keys[pygame.K_DOWN]:
        player_rect.y += 5
    
    # draw background
    screen.blit(background, (0,0))
    
    # draw player
    screen.blit(testplayer, player_rect)
    
    # update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()