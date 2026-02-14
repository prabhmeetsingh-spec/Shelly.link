import pygame
import random
import sys

# 1. Setup the Screen
pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("A Message for Shelly ❤️")
clock = pygame.time.Clock()

# 2. Define Colors
RED = (230, 50, 50)
PINK = (255, 100, 150)
WHITE = (255, 255, 255)
BLACK = (15, 15, 15)
GREEN = (46, 204, 113)
SOFT_PINK = (255, 240, 245)

# 3. Setup Fonts
font_title = pygame.font.SysFont("arial", 45, bold=True)
font_msg = pygame.font.SysFont("arial", 30, bold=True)
font_btn = pygame.font.SysFont("arial", 25, bold=True)

# 4. Firework Logic
class Particle:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.color = random.choice([RED, PINK, WHITE, (255, 255, 100)])
        self.vx, self.vy = random.uniform(-7, 7), random.uniform(-7, 7)
        self.life = 255 
    def update(self):
        self.x += self.vx; self.y += self.vy
        self.vy += 0.1
        self.life -= 5
    def draw(self, surf):
        if self.life > 0:
            pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), 3)

# 5. UI Elements
# This is the very first button she sees
start_btn_rect = pygame.Rect(WIDTH//2 - 150, HEIGHT//2 - 40, 300, 80)

# These are for the second stage
yes_rect = pygame.Rect(WIDTH//2 - 120, 350, 100, 50)
no_rect = pygame.Rect(WIDTH//2 + 20, 350, 100, 50)

# States: 'START', 'ASKING', 'ACCEPTED'
state = 'START'
particles = []

# 6. The Main Loop
while True:
    mx, my = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == 'START' and start_btn_rect.collidepoint(mx, my):
                state = 'ASKING'
            elif state == 'ASKING' and yes_rect.collidepoint(mx, my):
                state = 'ACCEPTED'

    # --- STATE 1: START ---
    if state == 'START':
        screen.fill(SOFT_PINK)
        pygame.draw.rect(screen, RED, start_btn_rect, border_radius=20)
        btn_txt = font_btn.render("Will you be my Valentine?", True, WHITE)
        screen.blit(btn_txt, (start_btn_rect.x + 35, start_btn_rect.y + 25))

    # --- STATE 2: ASKING (The Trick) ---
    elif state == 'ASKING':
        if no_rect.collidepoint(mx, my):
            no_rect.x = random.randint(50, WIDTH - 150)
            no_rect.y = random.randint(50, HEIGHT - 100)

        screen.fill(WHITE)
        txt = font_title.render("Will you be my Valentine Forever?", True, RED)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, 180))
        
        pygame.draw.rect(screen, GREEN, yes_rect, border_radius=15)
        pygame.draw.rect(screen, RED, no_rect, border_radius=15)
        screen.blit(font_btn.render("Yes", True, WHITE), (yes_rect.x+30, yes_rect.y+12))
        screen.blit(font_btn.render("No", True, WHITE), (no_rect.x+35, no_rect.y+12))

    # --- STATE 3: ACCEPTED (The Skyshots) ---
    elif state == 'ACCEPTED':
        screen.fill(BLACK)
        if random.random() < 0.15:
            fx, fy = random.randint(100, WIDTH-100), random.randint(100, HEIGHT-200)
            for _ in range(50): particles.append(Particle(fx, fy))
        
        for p in particles[:]:
            p.update(); p.draw(screen)
            if p.life <= 0: particles.remove(p)

        m1 = font_title.render("I love You So Much Shelly,", True, PINK)
        m2 = font_msg.render("I dont want anything without You.", True, WHITE)
        m3 = font_msg.render("You are my chota sa bacha. ❤️", True, WHITE)
        screen.blit(m1, (WIDTH//2 - m1.get_width()//2, 200))
        screen.blit(m2, (WIDTH//2 - m2.get_width()//2, 280))
        screen.blit(m3, (WIDTH//2 - m3.get_width()//2, 330))

    pygame.display.flip()
    clock.tick(60)

    