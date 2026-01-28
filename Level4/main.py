import pygame
import random

# Инициализация Pygame
pygame.init()
clock = pygame.time.Clock()

# Чтение карты из файла
with open('map.txt', 'r') as f:
    first_line = f.readline().strip()
    width, height = map(int, first_line.split())

    lines = []
    for _ in range(height):
        line = f.readline().rstrip('\n')
        if len(line) < width:
            line = line.ljust(width, ' ')
        lines.append(line[:width])


# Подготовка данных
grid = [list(line) for line in lines]

# Размер тайла под экран
screen_info = pygame.display.Info()
TILE = min((screen_info.current_w - 50) // width, (screen_info.current_h - 100) // height, 30)
screen = pygame.display.set_mode((width * TILE, height * TILE))
pygame.display.set_caption("Пакман")

# Поиск Пакмана и привидения + подсчёт точек
pacman = None
ghost = None
dots_count = 0

# Цвета
BLACK = (0, 0, 0)
BLUE = (24, 24, 200)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Счёт
score = 0

# Главный цикл игры
running = True
game_over = False
win = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    pygame.display.flip()
    clock.tick(8)

pygame.quit()