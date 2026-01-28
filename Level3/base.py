import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

# Загружаем картинку
apple = pygame.image.load("apple.png")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Очищаем экран (голубой фон)
    screen.fill((135, 206, 235))

    # 2. Наклеиваем яблоко в центр
    screen.blit(apple, (185, 135))

    # 3. Показываем результат
    pygame.display.flip()
    clock.tick(60)  # 60 кадров в секунду

pygame.quit()