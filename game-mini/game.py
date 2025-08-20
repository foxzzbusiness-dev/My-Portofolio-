import pygame, sys, random
pygame.init()
WIDTH, HEIGHT = 500, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("Catch the Ball")
WHITE = (255,255,255)
BLUE = (0,150,255)
RED = (255,0,0)
player = pygame.Rect(200, 350, 80, 20)
ball = pygame.Rect(random.randint(20,480), 0, 20, 20)
ball_speed = 5
score = 0
font = pygame.font.SysFont(None, 40)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.move_ip(-6, 0)
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.move_ip(6, 0)
    ball.move_ip(0, ball_speed)
    if ball.top > HEIGHT:
        ball.x = random.randint(20,480)
        ball.y = 0
    if player.colliderect(ball):
        score += 1
        ball.x = random.randint(20,480)
        ball.y = 0
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.ellipse(screen, RED, ball)
    text = font.render(f"Score: {score}", True, (0,0,0))
    screen.blit(text, (10,10))

    pygame.display.flip()
    clock.tick(60)
