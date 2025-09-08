import pygame, sys
pygame.init()

W, H = 500, 400
win = pygame.display.set_mode((W, H))
pygame.display.set_caption("Bouncing Ball with Paddle")

x, y, dx, dy, r = W//2, H//2, 3, 2, 20
paddle = pygame.Rect(W//2-40, H-20, 80, 10)  # NEW paddle

clock = pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: sys.exit()

    x += dx; y += dy

    # Bounce off walls
    if x-r <= 0 or x+r >= W: dx = -dx
    if y-r <= 0: dy = -dy
    if pygame.Rect(x-r,y-r,2*r,2*r).colliderect(paddle): dy = -dy  # NEW bounce off paddle

    # Move paddle with keys (NEW)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0: paddle.move_ip(-5,0)
    if keys[pygame.K_RIGHT] and paddle.right < W: paddle.move_ip(5,0)

    win.fill((0,0,0))
    pygame.draw.circle(win,(255,0,0),(x,y),r)
    pygame.draw.rect(win,(0,255,0),paddle)  # NEW draw paddle
    pygame.display.flip()
    clock.tick(60)