import pygame
import sys
import math

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2 Player Football Game")

# Colors
GREEN = (34, 139, 34)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
BLACK = (0, 0, 0)

# Clock for FPS control
clock = pygame.time.Clock()
FPS = 60

# Game settings
WIN_SCORE = 30

# Player settings
player_radius = 25
player_speed = 5

# Ball settings
ball_radius = 15
ball_friction = 0.98

# Fonts
font = pygame.font.SysFont("Arial", 40)
big_font = pygame.font.SysFont("Arial", 70)

# Create players
player1 = pygame.Vector2(200, HEIGHT // 2)
player2 = pygame.Vector2(WIDTH - 200, HEIGHT // 2)

# Ball
ball = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
ball_velocity = pygame.Vector2(0, 0)

# Scores
score1 = 0
score2 = 0

# Game state
game_over = False


def reset_positions():
    global ball_velocity
    player1.update(200, HEIGHT // 2)
    player2.update(WIDTH - 200, HEIGHT // 2)
    ball.update(WIDTH // 2, HEIGHT // 2)
    ball_velocity = pygame.Vector2(0, 0)


def draw_field():
    screen.fill(GREEN)

    # Middle line
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 5)

    # Center circle
    pygame.draw.circle(screen, WHITE, (WIDTH // 2, HEIGHT // 2), 100, 5)

    # Goals
    pygame.draw.rect(screen, WHITE, (0, HEIGHT//2 - 100, 10, 200))
    pygame.draw.rect(screen, WHITE, (WIDTH - 10, HEIGHT//2 - 100, 10, 200))


def draw_objects():
    pygame.draw.circle(screen, RED, (int(player1.x), int(player1.y)), player_radius)
    pygame.draw.circle(screen, BLUE, (int(player2.x), int(player2.y)), player_radius)
    pygame.draw.circle(screen, WHITE, (int(ball.x), int(ball.y)), ball_radius)


def move_players(keys):
    # Player 1 - WASD
    if keys[pygame.K_w]:
        player1.y -= player_speed
    if keys[pygame.K_s]:
        player1.y += player_speed
    if keys[pygame.K_a]:
        player1.x -= player_speed
    if keys[pygame.K_d]:
        player1.x += player_speed

    # Player 2 - Arrow keys
    if keys[pygame.K_UP]:
        player2.y -= player_speed
    if keys[pygame.K_DOWN]:
        player2.y += player_speed
    if keys[pygame.K_LEFT]:
        player2.x -= player_speed
    if keys[pygame.K_RIGHT]:
        player2.x += player_speed

    # Keep players inside screen
    for player in [player1, player2]:
        player.x = max(player_radius, min(WIDTH - player_radius, player.x))
        player.y = max(player_radius, min(HEIGHT - player_radius, player.y))


def handle_ball_collision(player, kick_key, keys):
    global ball,ball_velocity

    distance = player.distance_to(ball)

    if distance < player_radius + ball_radius:
         if keys[kick_key]:
            direction = ball - player
            if direction.length() != 0:
                direction = direction.normalize()
                ball_velocity = direction * 12
        # if keys[kick_key]:
        #     direction = (ball - player).normalize()
        #     ball_velocity = direction * 12


# def move_ball():
#     global score1, score2, game_over
def move_ball():
    global ball, ball_velocity, score1, score2, game_over

    
    ball += ball_velocity               # is giving error
    ball_velocity *= ball_friction

    # Bounce top/bottom
    if ball.y <= ball_radius or ball.y >= HEIGHT - ball_radius:
        ball_velocity.y *= -1

    # Goal detection
    if ball.x <= 0:
        score2 += 1
        reset_positions()

    if ball.x >= WIDTH:
        score1 += 1
        reset_positions()

    # Win condition
    if score1 >= WIN_SCORE or score2 >= WIN_SCORE:
        game_over = True


def draw_score():
    score_text = font.render(f"{score1}  -  {score2}", True, WHITE)
    screen.blit(score_text, (WIDTH//2 - 60, 20))


def draw_game_over():
    winner = "Player 1 Wins!" if score1 > score2 else "Player 2 Wins!"
    text = big_font.render(winner, True, BLACK)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 50))


# Main Game Loop
while True:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if not game_over:
        move_players(keys)
        handle_ball_collision(player1, pygame.K_SPACE, keys)
        handle_ball_collision(player2, pygame.K_RSHIFT, keys)
        move_ball()

    draw_field()
    draw_objects()
    draw_score()

    if game_over:
        draw_game_over()

    pygame.display.flip()