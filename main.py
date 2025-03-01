import pygame
import random

# Ініціалізація Pygame
pygame.init()

# Розміри вікна
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shooter Game")

# Завантаження зображень (заміни своїми файлами)
background_img = pygame.image.load("background.jpg")  # Фон
player_img = pygame.image.load("player.png")  # Гравець
enemy_img = pygame.image.load("enemy.png")  # Ворог
bullet_img = pygame.image.load("bullet.png")  # Куля

# Масштабування зображень
player_img = pygame.transform.scale(player_img, (60, 60))
enemy_img = pygame.transform.scale(enemy_img, (50, 50))
bullet_img = pygame.transform.scale(bullet_img, (10, 20))
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))

# Клас Гравця
class Player:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT - 80
        self.width = 60
        self.height = 60
        self.speed = 5
        self.health = 5  # 5 життів
        self.bullets = []

    def draw(self):
        screen.blit(player_img, (self.x, self.y))
        for bullet in self.bullets:
            screen.blit(bullet_img, (bullet.x, bullet.y))

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.width:
            self.x += self.speed

    def shoot(self):
        bullet = pygame.Rect(self.x + self.width // 2 - 5, self.y, 10, 20)
        self.bullets.append(bullet)

    def update_bullets(self):
        for bullet in self.bullets[:]:
            bullet.y -= 7
            if bullet.y < 0:
                self.bullets.remove(bullet)

# Клас Ворогів
class Enemy:
    def __init__(self):
        self.x = random.randint(0, WIDTH - 50)
        self.y = -50
        self.width = 50
        self.height = 50
        self.speed = random.randint(2, 4)

    def draw(self):
        screen.blit(enemy_img, (self.x, self.y))

    def move(self):
        self.y += self.speed

# Ініціалізація гравця та ворогів
player = Player()
enemies = []
spawn_timer = 0

# Головний ігровий цикл
running = True
clock = pygame.time.Clock()

while running:
    screen.blit(background_img, (0, 0))  # Фон
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            player.shoot()

    # Оновлення об'єктів
    player.move(keys)
    player.update_bullets()

    spawn_timer += 1
    if spawn_timer > 50:
        enemies.append(Enemy())
        spawn_timer = 0

    for enemy in enemies[:]:
        enemy.move()
        if enemy.y > HEIGHT:  # Ворог пройшов екран
            enemies.remove(enemy)
            player.health -= 1  # Гравець втрачає HP
        for bullet in player.bullets[:]:
            if enemy.x < bullet.x < enemy.x + enemy.width and enemy.y < bullet.y < enemy.y + enemy.height:
                enemies.remove(enemy)
                player.bullets.remove(bullet)
                break

    # Малювання всіх елементів
    player.draw()
    for enemy in enemies:
        enemy.draw()

    # Відображення здоров'я
    font = pygame.font.Font(None, 36)
    health_text = font.render(f"HP: {player.health}", True, (255, 0, 0))
    screen.blit(health_text, (10, 10))

    # Перевірка програшу
    if player.health <= 0:
        screen.fill((0, 0, 0))
        game_over_text = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(game_over_text, (WIDTH // 2 - 50, HEIGHT // 2))
        pygame.display.flip()
        pygame.time.delay(2000)
        running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()