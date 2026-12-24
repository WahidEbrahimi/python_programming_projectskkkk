
import pygame

# Initialize pygame
pygame.init()

# Create game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My First 2D Game")

# Colors
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)

# Player
player = pygame.Rect(100, 100, 50, 50)

# Game clock
clock = pygame.time.Clock()

running = True

while running:

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:
        player.x += 5

    if keys[pygame.K_LEFT]:
        player.x -= 5

    if keys[pygame.K_UP]:
        player.y -= 5

    if keys[pygame.K_DOWN]:
        player.y += 5

    # Draw
    screen.fill(BLACK)
    pygame.draw.rect(screen, BLUE, player)

    pygame.display.update()

    clock.tick(60)

pygame.quit()
