import pygame
import random

# constants for the windows width and height values
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720

# the RGB values for the colors used in the game
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)

def main():
    # GAME SETUP
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pong")

    # paddles
    paddle_1_rect = pygame.Rect(30, 0, 7, 100)
    paddle_2_rect = pygame.Rect(SCREEN_WIDTH - 50, 0, 7, 100)

    # ball
    ball_rect = pygame.Rect(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 25, 25)

    # paddle speeds
    paddle_1_move = 0
    paddle_2_move = 0

    # clock object for time tracking
    clock = pygame.time.Clock()

    # game state
    started = False

    def reset_ball():
        """reset ball to the center with random direction"""
        nonlocal ball_rect, ball_accel_x, ball_accel_y, started
        ball_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ball_accel_x = random.randint(2, 4) * 0.1
        ball_accel_y = random.randint(2, 4) * 0.1
        if random.randint(1, 2) == 1:
            ball_accel_x *= -1
        if random.randint(1, 2) == 1:
            ball_accel_y *= -1
        started = False

    # initial ball setup
    reset_ball()

    # GAME LOOP
    while True:
        delta_time = clock.tick(60)
        screen.fill(COLOR_BLACK)

        if not started:
            # draw menu text
            font = pygame.font.SysFont('Consolas', 30)
            text = font.render('Press Space to Start', True, COLOR_WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, text_rect)
            pygame.display.flip()

            # wait for input
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        started = True
            continue  # skip rest of loop until started again

        # handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    paddle_1_move = -0.5
                if event.key == pygame.K_s:
                    paddle_1_move = 0.5
                if event.key == pygame.K_UP:
                    paddle_2_move = -0.5
                if event.key == pygame.K_DOWN:
                    paddle_2_move = 0.5
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_w, pygame.K_s):
                    paddle_1_move = 0.0
                if event.key in (pygame.K_UP, pygame.K_DOWN):
                    paddle_2_move = 0.0

        # move paddles but keep them on screen
        if 0 <= paddle_1_rect.top + paddle_1_move * delta_time and paddle_1_rect.bottom + paddle_1_move * delta_time <= SCREEN_HEIGHT:
            paddle_1_rect.top += paddle_1_move * delta_time
        if 0 <= paddle_2_rect.top + paddle_2_move * delta_time and paddle_2_rect.bottom + paddle_2_move * delta_time <= SCREEN_HEIGHT:
            paddle_2_rect.top += paddle_2_move * delta_time

        # move ball
        ball_rect.left += ball_accel_x * delta_time
        ball_rect.top += ball_accel_y * delta_time

        # collision with top/bottom walls
        if ball_rect.top <= 0:
            ball_accel_y *= -1
            ball_rect.top = 0
        if ball_rect.bottom >= SCREEN_HEIGHT:
            ball_accel_y *= -1
            ball_rect.bottom = SCREEN_HEIGHT

        # collision with paddles
        if paddle_1_rect.colliderect(ball_rect) and ball_accel_x < 0:
            ball_accel_x *= -1.05
            ball_accel_y *= 1.05
        if paddle_2_rect.colliderect(ball_rect) and ball_accel_x > 0:
            ball_accel_x *= -1.05
            ball_accel_y *= 1.05

        # if ball goes past left or right → reset to menu
        if ball_rect.left <= 0 or ball_rect.right >= SCREEN_WIDTH:
            reset_ball()

        # draw paddles and ball
        pygame.draw.rect(screen, COLOR_WHITE, paddle_1_rect)
        pygame.draw.rect(screen, COLOR_WHITE, paddle_2_rect)
        pygame.draw.rect(screen, COLOR_WHITE, ball_rect)

        pygame.display.update()

if __name__ == '__main__':
    main()
