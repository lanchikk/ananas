import pygame

pygame.init()

win_width = 800
win_height = 500
FPS = 60
run = True

win = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Maze")
clock = pygame.time.Clock()

pygame.mixer.music.load("jungles.ogg")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.2)

background = pygame.transform.scale(pygame.image.load("background.jpg"), (win_width, win_height))


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, image, x, y, w, h, speed):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image), (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def draw(self):
        win.blit(self.image, (self.rect.x, self.rect.y))


class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h, color=(100, 200, 100)):
        super().__init__()
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color

    def draw(self):
        pygame.draw.rect(win, self.color, self.rect)



class Player(GameSprite):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.x < win_width - self.rect.width:
            self.rect.x += self.speed
        if keys[pygame.K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_s] and self.rect.y < win_height - self.rect.height:
            self.rect.y += self.speed


class Enemy(GameSprite):
    def __init__(self, image, x, y, w, h, speed, distance, direction):
        super().__init__(image, x, y, w, h, speed)
        self.distance = distance
        self.direction = direction
        self.start_x = x
        self.start_y = y

    def update(self):
        if self.direction == "up":
            if abs(self.rect.y - self.start_y) < self.distance:
                self.rect.y -= self.speed
            else:
                self.direction = "down"
                self.start_x = self.rect.x
                self.start_y = self.rect.y
        elif self.direction == "down":
            if abs(self.rect.y - self.start_y) < self.distance:
                self.rect.y += self.speed
            else:
                self.direction = "up"
                self.start_x = self.rect.x
                self.start_y = self.rect.y
        elif self.direction == "right":
            if abs(self.rect.x - self.start_x) < self.distance:
                self.rect.x += self.speed
            else:
                self.direction = "left"
                self.start_x = self.rect.x
                self.start_y = self.rect.y
        elif self.direction == "left":
            if abs(self.rect.x - self.start_x) < self.distance:
                self.rect.x -= self.speed
            else:
                self.direction = "right"
                self.start_x = self.rect.x
                self.start_y = self.rect.y


player = Player("hero.png", 100, 100, 50, 50, 3)
treasure = GameSprite("treasure.png", 700, 400, 100, 100, "")
walls = [
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 1, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
    Wall(0, 0, 800, 10, color=(0, 0, 0)),
]
enemys = [
    Enemy("cyborg.png", 0, 0, 50, 50, 2, 200, 'right'),
    Enemy("cyborg.png", 0, 0, 50, 50, 2, 200, 'right')
]
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    if not player.rect.colliderect(treasure.rect):
        win.blit(background, (0, 0))
        player.update()
        player.draw()
        treasure.draw()


        for enemy in enemys:
            if player.rect.colliderect(enemy.rect):
                player.rect.x = 20
                player.rect.y = 100
            enemy.update()
            enemy.draw()

        for wall in walls:
            if player.rect.colliderect(wall.rect):
                player.rect.x = 20
                player.rect.y = 100
            wall.draw()

    else:
        win.fill((100, 200, 100))
        f = pygame.font.Font(None, 70)
        text = f.render("оу ес", True, (255, 255, 255))
        win.blit(text, (win_width // 3, win_height // 2))
    pygame.display.update()
    clock.tick(FPS)