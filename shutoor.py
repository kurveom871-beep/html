import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Shooter")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Player settings
player = pygame.Rect(375, 500, 50, 50)
player_speed = 5

# Bullet settings
bullets = []
bullet_speed = 7

# Enemy settings
enemies = []
enemy_speed = 3
spawn_timer = 0

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)  # 60 FPS
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += player_speed
    if keys[pygame.K_SPACE]:
        bullets.append(pygame.Rect(player.centerx - 2, player.top, 5, 10))

    # Update bullets
    for bullet in bullets[:]:
        bullet.y -= bullet_speed
        if bullet.bottom < 0:
            bullets.remove(bullet)

    # Spawn enemies
    spawn_timer += 1
    if spawn_timer > 30:
        enemies.append(pygame.Rect(random.randint(0, WIDTH - 50), 0, 50, 50))
        spawn_timer = 0

    # Update enemies
    for enemy in enemies[:]:
        enemy.y += enemy_speed
        if enemy.top > HEIGHT:
            enemies.remove(enemy)

    # Collision detection
    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if enemy.colliderect(bullet):
                enemies.remove(enemy)
                bullets.remove(bullet)
                break

    # Draw player
    pygame.draw.rect(screen, RED, player)

    # Draw bullets
    for bullet in bullets:
        pygame.draw.rect(screen, (0, 0, 0), bullet)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, (0, 100, 200), enemy)

    pygame.display.flip()

pygame.quit()
