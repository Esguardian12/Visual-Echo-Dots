import pygame,random,sys
pygame.init()
W, H = 1000, 700
screen = pygame.display.set_mode((W,H))
clock = pygame.time.Clock()
GREEN =(0,255,120)
BLACK =(0,0,0)
class Dot:
    def __init__(self):self.reset()
    def reset(self):
        self.x = random.randint(0, W)
        self.y = random.randint(0, H)
        self.tx = random.randint(0, W)
        self.ty = random.randint(0, H)
        self.s = random.uniform(0.4,0.9)
        self.r = random.uniform(2,3)
    def update(self):
        self.x += (self.tx - self.x)*self.s*0.02
        self.y += (self.ty - self.y)*self.s*0.02
        if abs(self.x - self.tx) < 2 :self.reset()
    def draw(self):
        pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y)), self.r)
        pygame.draw.circle(screen, BLACK, (int(self.x), int(self.y)), self.r+8, 2)
class Wave:
    def __init__(self):
        self.r = 0
        self.a = 200
    def update(self):
        self.r += 8
        self.a -= 3
    def draw(self):
        if self.a > 0:
            s = pygame.Surface((W, H), pygame.SRCALPHA)
            pygame.draw.circle(s, (0,255,120,self.a),(W//2,H//2),self.r,3)
            screen.blit(s,(0,0))
dots = [Dot() for _ in range(120)]
waves = []
t = 0
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.fill(BLACK)
    for d in dots:
        d.update()
        d.draw()
    t += 1
    if t > 90:
        waves.append(Wave())
        t = 0
    for w in waves[:]:
        w.update()
        w.draw()
        if w.a <= 0: waves.remove(w)
    pygame.display.flip()
    clock.tick(60)