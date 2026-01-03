import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
FPS = 10

# Цвета
BACKGROUND = (15, 56, 15)
GRID_COLOR = (20, 80, 20)
SNAKE_COLOR = (50, 205, 50)
SNAKE_HEAD_COLOR = (34, 139, 34)
FOOD_COLOR = (220, 20, 60)
TEXT_COLOR = (255, 255, 255)
BORDER_COLOR = (0, 100, 0)

# Направления
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.length = 3
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = RIGHT
        self.score = 0
        self.grow_pending = 2  # Змейка начинается с длины 3

    def get_head_position(self):
        return self.positions[0]

    def turn(self, point):
        # Не позволяем змейке развернуться на 180 градусов
        if (point[0] * -1, point[1] * -1) == self.direction:
            return
        else:
            self.direction = point

    def move(self):
        head = self.get_head_position()
        x, y = self.direction
        new_x = (head[0] + x) % GRID_WIDTH
        new_y = (head[1] + y) % GRID_HEIGHT
        new_position = (new_x, new_y)

        # Проверка на столкновение с собой
        if new_position in self.positions[1:]:
            return False

        self.positions.insert(0, new_position)

        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.positions.pop()

        return True

    def grow(self):
        self.grow_pending += 1
        self.score += 10
        self.length += 1

    def draw(self, surface):
        for i, p in enumerate(self.positions):
            # Рисуем голову змейки другим цветом
            color = SNAKE_HEAD_COLOR if i == 0 else SNAKE_COLOR

            # Создаем прямоугольник для сегмента змейки
            rect = pygame.Rect(
                p[0] * GRID_SIZE,
                p[1] * GRID_SIZE,
                GRID_SIZE, GRID_SIZE
            )

            # Рисуем сегмент змейки с закругленными углами
            pygame.draw.rect(surface, color, rect, border_radius=8)

            # Добавляем глаза на голову змейки
            if i == 0:
                # Определяем положение глаз в зависимости от направления
                eye_size = GRID_SIZE // 5
                if self.direction == RIGHT:
                    left_eye = (rect.right - eye_size*2, rect.top + eye_size*2)
                    right_eye = (rect.right - eye_size*2, rect.bottom - eye_size*3)
                elif self.direction == LEFT:
                    left_eye = (rect.left + eye_size, rect.top + eye_size*2)
                    right_eye = (rect.left + eye_size, rect.bottom - eye_size*3)
                elif self.direction == UP:
                    left_eye = (rect.left + eye_size*2, rect.top + eye_size)
                    right_eye = (rect.right - eye_size*3, rect.top + eye_size)
                else:  # DOWN
                    left_eye = (rect.left + eye_size*2, rect.bottom - eye_size*2)
                    right_eye = (rect.right - eye_size*3, rect.bottom - eye_size*2)

                # Рисуем глаза
                pygame.draw.circle(surface, (255, 255, 255), left_eye, eye_size)
                pygame.draw.circle(surface, (255, 255, 255), right_eye, eye_size)
                pygame.draw.circle(surface, (0, 0, 0), left_eye, eye_size//2)
                pygame.draw.circle(surface, (0, 0, 0), right_eye, eye_size//2)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.randomize_position()

    def randomize_position(self):
        self.position = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1)
        )

    def draw(self, surface):
        rect = pygame.Rect(
            self.position[0] * GRID_SIZE,
            self.position[1] * GRID_SIZE,
            GRID_SIZE, GRID_SIZE
        )

        # Рисуем еду в виде яблока
        pygame.draw.rect(surface, FOOD_COLOR, rect, border_radius=10)

        # Добавляем небольшой стебель
        stem_rect = pygame.Rect(
            rect.centerx - GRID_SIZE//10,
            rect.top - GRID_SIZE//4,
            GRID_SIZE//5,
            GRID_SIZE//4
        )
        pygame.draw.rect(surface, (139, 69, 19), stem_rect, border_radius=2)

        # Добавляем маленький листик
        leaf_points = [
            (rect.centerx + GRID_SIZE//10, rect.top - GRID_SIZE//8),
            (rect.centerx + GRID_SIZE//4, rect.top),
            (rect.centerx + GRID_SIZE//10, rect.top + GRID_SIZE//8)
        ]
        pygame.draw.polygon(surface, (34, 139, 34), leaf_points)

def draw_grid(surface):
    for y in range(0, HEIGHT, GRID_SIZE):
        for x in range(0, WIDTH, GRID_SIZE):
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, GRID_COLOR, rect, 1)

def draw_score(surface, score, high_score):
    font = pygame.font.SysFont('arial', 25)

    # Отображаем текущий счет
    score_text = font.render(f'Счет: {score}', True, TEXT_COLOR)
    surface.blit(score_text, (10, 10))

    # Отображаем рекорд
    high_score_text = font.render(f'Рекорд: {high_score}', True, TEXT_COLOR)
    surface.blit(high_score_text, (WIDTH - high_score_text.get_width() - 10, 10))

    # Отображаем управление
    controls_font = pygame.font.SysFont('arial', 18)
    controls_text = controls_font.render('Управление: стрелки, R - перезапуск, ESC - выход', True, TEXT_COLOR)
    surface.blit(controls_text, (WIDTH // 2 - controls_text.get_width() // 2, HEIGHT - 30))

def draw_game_over(surface, score):
    font_large = pygame.font.SysFont('arial', 50)
    font_small = pygame.font.SysFont('arial', 30)

    # Полупрозрачный фон
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    surface.blit(overlay, (0, 0))

    # Текст "Игра окончена"
    game_over_text = font_large.render('ИГРА ОКОНЧЕНА', True, (255, 50, 50))
    surface.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 3))

    # Текст с итоговым счетом
    score_text = font_small.render(f'Ваш счет: {score}', True, TEXT_COLOR)
    surface.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2))

    # Инструкция для перезапуска
    restart_text = font_small.render('Нажмите R для новой игры', True, TEXT_COLOR)
    surface.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 50))

    # Инструкция для выхода
    exit_text = font_small.render('Нажмите ESC для выхода', True, TEXT_COLOR)
    surface.blit(exit_text, (WIDTH // 2 - exit_text.get_width() // 2, HEIGHT // 2 + 100))

def main():
    # Создание окна
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Змейка')
    clock = pygame.time.Clock()

    # Создание объектов игры
    snake = Snake()
    food = Food()

    # Загрузка рекорда
    try:
        with open('snake_high_score.txt', 'r') as f:
            high_score = int(f.read())
    except:
        high_score = 0

    game_over = False

    # Основной игровой цикл
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # Сохранение рекорда перед выходом
                with open('snake_high_score.txt', 'w') as f:
                    f.write(str(high_score))
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        # Перезапуск игры
                        snake.reset()
                        food.randomize_position()
                        game_over = False
                    elif event.key == pygame.K_ESCAPE:
                        # Сохранение рекорда перед выходом
                        with open('snake_high_score.txt', 'w') as f:
                            f.write(str(high_score))
                        pygame.quit()
                        sys.exit()
                else:
                    # Управление змейкой
                    if event.key == pygame.K_UP:
                        snake.turn(UP)
                    elif event.key == pygame.K_DOWN:
                        snake.turn(DOWN)
                    elif event.key == pygame.K_LEFT:
                        snake.turn(LEFT)
                    elif event.key == pygame.K_RIGHT:
                        snake.turn(RIGHT)
                    elif event.key == pygame.K_ESCAPE:
                        # Сохранение рекорда перед выходом
                        with open('snake_high_score.txt', 'w') as f:
                            f.write(str(high_score))
                        pygame.quit()
                        sys.exit()

        if not game_over:
            # Движение змейки
            if not snake.move():
                game_over = True
                if snake.score > high_score:
                    high_score = snake.score

            # Проверка, съела ли змейка еду
            if snake.get_head_position() == food.position:
                snake.grow()
                food.randomize_position()

                # Убедимся, что еда не появилась внутри змейки
                while food.position in snake.positions:
                    food.randomize_position()

        # Отрисовка
        screen.fill(BACKGROUND)
        draw_grid(screen)

        # Рисуем границу игрового поля
        pygame.draw.rect(screen, BORDER_COLOR, (0, 0, WIDTH, HEIGHT), 4)

        snake.draw(screen)
        food.draw(screen)
        draw_score(screen, snake.score, high_score)

        if game_over:
            draw_game_over(screen, snake.score)

        pygame.display.update()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
