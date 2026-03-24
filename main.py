import pygame
import random
import json
import os

# Initialize Pygame
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Snake block size and speed
BLOCK_SIZE = 20
SNAKE_SPEED = 15

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Classic Snake Game')

# Clock to control game speed
clock = pygame.time.Clock()

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def get_high_score():
    try:
        if os.path.exists('highscore.json'):
            with open('highscore.json', 'r') as f:
                data = json.load(f)
                return data.get('highscore', 0)
        return 0
    except:
        return 0

def save_high_score(score):
    try:
        high_score = get_high_score()
        if score > high_score:
            with open('highscore.json', 'w') as f:
                json.dump({'highscore': score}, f)
    except:
        pass

def draw_score(score, high_score):
    score_surface = score_font.render(f"Score: {score}  High Score: {high_score}", True, WHITE)
    screen.blit(score_surface, [10, 10])

def draw_snake(block_size, snake_list):
    for x in snake_list:
        pygame.draw.rect(screen, GREEN, [x[0], x[1], block_size, block_size])

def message(msg, color, y_displace=0):
    mesg = font_style.render(msg, True, color)
    rect = mesg.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + y_displace))
    screen.blit(mesg, rect)

def start_screen():
    screen.fill(BLACK)
    message("Welcome to Snake Game!", WHITE, -50)
    message("Use Arrow Keys to move.", WHITE, 0)
    message("Press C to Play or Q to Quit", RED, 50)
    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()
                if event.key == pygame.K_c:
                    waiting = False

def gameLoop():
    game_over = False
    game_close = False

    # Initial coordinates
    x1 = SCREEN_WIDTH / 2
    y1 = SCREEN_HEIGHT / 2

    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1

    # Randomly place food
    foodx = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / float(BLOCK_SIZE)) * float(BLOCK_SIZE)
    foody = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / float(BLOCK_SIZE)) * float(BLOCK_SIZE)

    high_score = get_high_score()

    while not game_over:

        while game_close == True:
            screen.fill(BLACK)
            message(f"You Lost! Final Score: {Length_of_snake - 1}", RED, -50)
            message("Press C-Play Again or Q-Quit", WHITE, 50)
            draw_score(Length_of_snake - 1, high_score)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -BLOCK_SIZE
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = BLOCK_SIZE
                    x1_change = 0

        # Boundary checks
        if x1 >= SCREEN_WIDTH or x1 < 0 or y1 >= SCREEN_HEIGHT or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, [foodx, foody, BLOCK_SIZE, BLOCK_SIZE])

        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)

        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        # Self collision
        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        draw_snake(BLOCK_SIZE, snake_List)
        draw_score(Length_of_snake - 1, high_score)

        pygame.display.update()

        # Food eating check
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / float(BLOCK_SIZE)) * float(BLOCK_SIZE)
            foody = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / float(BLOCK_SIZE)) * float(BLOCK_SIZE)
            Length_of_snake += 1
            if Length_of_snake - 1 > high_score:
                high_score = Length_of_snake - 1
                save_high_score(high_score)

        clock.tick(SNAKE_SPEED)

    pygame.quit()
    quit()

if __name__ == "__main__":
    start_screen()
    gameLoop()
