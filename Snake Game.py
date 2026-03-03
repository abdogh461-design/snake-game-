import pygame
import random
import sys

# ---------- SETUP ----------
pygame.init()
WIDTH, HEIGHT = 600, 400
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Python")
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont(None, 30)

# ---------- HIGH SCORE ----------
def load_highscore():
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read())
    except:
        return 0

def save_highscore(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

highscore = load_highscore()

# ---------- GAME VARIABLES ----------
snake = [(100, 100)]
direction = (BLOCK, 0)
food = (
    random.randrange(0, WIDTH, BLOCK),
    random.randrange(0, HEIGHT, BLOCK)
)
score = 0

# ---------- MAIN LOOP ----------
running = True
while running:
    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and direction != (0, BLOCK):
        direction = (0, -BLOCK)
    if keys[pygame.K_DOWN] and direction != (0, -BLOCK):
        direction = (0, BLOCK)
    if keys[pygame.K_LEFT] and direction != (BLOCK, 0):
        direction = (-BLOCK, 0)
    if keys[pygame.K_RIGHT] and direction != (-BLOCK, 0):
        direction = (BLOCK, 0)

    # Move snake
    head_x = snake[0][0] + direction[0]
    head_y = snake[0][1] + direction[1]
    new_head = (head_x, head_y)

    # Game over conditions
    if (
        new_head in snake or
        head_x < 0 or head_x >= WIDTH or
        head_y < 0 or head_y >= HEIGHT
    ):
        if score > highscore:
            save_highscore(score)
        break

    snake.insert(0, new_head)

    # Eat food
    if new_head == food:
        score += 1
        food = (
            random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK)
        )
    else:
        snake.pop()

    # Draw
    screen.fill(BLACK)

    for block in snake:
        pygame.draw.rect(screen, GREEN, (*block, BLOCK, BLOCK))

    pygame.draw.rect(screen, RED, (*food, BLOCK, BLOCK))

    score_text = font.render(f"Score: {score}  High: {highscore}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
sys.exit()
