import pygame
import math
import random

# executive decision: one pixel is 10x10

pygame.init()

SCREEN_WIDTH = 640 
SCREEN_HEIGHT = 360
PIXEL_SIZE = 10

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # set display size
clock = pygame.time.Clock() # amazing clock
running = True

delta = 0
player_dir = pygame.math.Vector2(0, 0)

player_pixels = [(19, 18), (20, 18), (21, 18)]

apple_pixels = [(10, 5)]

total_time = 0
prev_time = 0

while running:

    dt = clock.tick(100) / 1000
    total_time += dt
    if total_time - prev_time >= 0.05:
        # advance snake
        prev_time = total_time
        if player_dir != pygame.math.Vector2(0, 0):
            if player_pixels[-1] not in apple_pixels:
                player_pixels.pop(0)
            else:
                apple_pixels.remove(player_pixels[-1])
                apple_pixels.append((random.randint(1, SCREEN_WIDTH // PIXEL_SIZE), random.randint(1, SCREEN_HEIGHT // PIXEL_SIZE)))
            player_pixels.append(player_pixels[-1] + player_dir)
            if player_pixels[-1][0] > SCREEN_WIDTH // PIXEL_SIZE or player_pixels[-1][0] < 0 \
                or player_pixels[-1][1] > SCREEN_HEIGHT // PIXEL_SIZE or player_pixels[-1][1] < 0:
                running = False
                                       


    # !!!! NO CODE DRAWING ANYTHING GOES ABOVE HERE
    screen.fill("black")
   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_just_pressed()
    if keys[pygame.K_ESCAPE]:
        running = False
    if keys[pygame.K_w] and player_dir != pygame.math.Vector2(0, 1):
        player_dir = pygame.math.Vector2(0, -1) 
    elif keys[pygame.K_s] and player_dir != pygame.math.Vector2(0, -1):
        player_dir = pygame.math.Vector2(0, 1) 
    elif keys[pygame.K_a] and player_dir != pygame.math.Vector2(1, 0):
        player_dir = pygame.math.Vector2(-1, 0) 
    elif keys[pygame.K_d] and player_dir != pygame.math.Vector2(-1, 0):
        player_dir = pygame.math.Vector2(1, 0) 

    for pixel in player_pixels:
        pygame.draw.rect(screen, "white", (pixel[0] * PIXEL_SIZE, pixel[1] * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE))
    for pixel in apple_pixels:
        pygame.draw.rect(screen, "red", (pixel[0] * PIXEL_SIZE, pixel[1] * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE))

    # !!!! NO CODE DRAWING ANYTHING GOES BELOW HERE
    pygame.display.flip() # wow this is really similar to openGL

pygame.quit()

    