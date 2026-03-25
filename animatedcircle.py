import pygame
import sys
import random

# --- User Input ---
radius = int(input("Enter circle radius (e.g. 30): "))
speed = int(input("Enter movement speed (e.g. 5): "))

# --- Init ---
pygame.init()
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Arrow Key Controlled Circle")

clock = pygame.time.Clock()

# Circle properties
x, y = width // 2, height // 2
color = (0, 255, 0)

running = True

# --- Game Loop ---
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            # Quit
            if event.key == pygame.K_ESCAPE:
                running = False

            # Change color
            elif event.key == pygame.K_c:
                color = (random.randint(0,255),
                         random.randint(0,255),
                         random.randint(0,255))

    # --- CONTINUOUS MOVEMENT WITH ARROW KEYS ---
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed

    # Diagonal movement works automatically by pressing 2 keys

    # Keep circle inside window
    x = max(radius, min(width - radius, x))
    y = max(radius, min(height - radius, y))

    pygame.draw.circle(screen, color, (x, y), radius)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()